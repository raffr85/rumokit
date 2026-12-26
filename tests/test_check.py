import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
import unittest
from unittest import mock

PLUGIN = Path(__file__).resolve().parents[1]
HOOKS = json.loads((PLUGIN / "hooks/hooks.json").read_text(encoding="utf-8"))["hooks"]


def registered(event: str) -> str:
    """The command as the host runs it. On Windows the host replaces the variable first."""
    entry = HOOKS[event][0]["hooks"][0]
    if os.name == "nt":
        return entry["commandWindows"].replace("${CLAUDE_PLUGIN_ROOT}", str(PLUGIN))
    return entry["command"]


class Session:
    """Drives the registered commands the way a host does."""

    def __init__(self, folder: Path, git: bool = True):
        self.data, self.repo = folder / "data", folder / "my repo"
        self.repo.mkdir()
        if git:
            self.git("init", "-q")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.repo), "-c", "user.name=x", "-c", "user.email=x@x", *args], check=True, capture_output=True)

    def write(self, name, text):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "x")

    def fire(self, event, raw=None, **fields):
        body = raw if raw is not None else json.dumps({"hook_event_name": event, "session_id": "s-1", "cwd": str(self.repo), **fields})
        env = {**os.environ, "CLAUDE_PLUGIN_ROOT": str(PLUGIN), "CLAUDE_PLUGIN_DATA": str(self.data)}
        env.pop("PLUGIN_DATA", None)
        done = subprocess.run(registered(event), shell=True, input=body, capture_output=True, text=True, encoding="utf-8", env=env)
        assert done.returncode == 0, done.stderr
        return json.loads(done.stdout) if done.stdout.strip() else None

    def say(self, text):
        return self.fire("UserPromptSubmit", prompt=text)

    def edit(self, name, text):
        self.write(name, text)
        self.fire("PostToolUse", tool_name="Edit", tool_input={"file_path": str(self.repo / name)})

    def run(self, command):
        self.fire("PostToolUse", tool_name="Bash", tool_input={"command": command})

    def stop(self, **fields):
        answer = self.fire("Stop", **{"stop_hook_active": False, "last_assistant_message": "Pronto.", **fields})
        return answer and answer["reason"]


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="with space ")
        self.addCleanup(self.temp.cleanup)
        self.s = Session(Path(self.temp.name))

    def test_the_reply_is_held_once_with_the_persons_words(self):
        self.s.say("nesse painel nunca mostra o sobrenome, tá? e arruma o rodapé")
        self.s.edit("a.py", "x = 1\n")
        self.assertIsNotNone(self.s.stop())
        self.s.say("agora faz a tela de alunos")
        self.s.edit("b.py", "y = 1\n")
        held = self.s.stop()
        self.assertIn("[1] nesse painel nunca mostra o sobrenome, tá? e arruma o rodapé", held)
        self.assertIn("[2, the current request] agora faz a tela de alunos", held)
        self.assertIn("b.py", held.split("Changed since")[1])
        self.assertIsNone(self.s.stop())

    def test_a_reply_that_any_hook_already_held_is_not_held_again(self):
        self.s.say("faz")
        self.s.edit("a.py", "1\n")
        self.assertIsNone(self.s.stop(stop_hook_active=True))
        self.assertIsNotNone(self.s.stop())

    def test_talk_without_work_is_not_held(self):
        self.s.say("o que acha de trocar o banco?")
        self.s.run("ls")
        self.assertIsNone(self.s.stop())
        self.s.say("e o prazo?")
        self.s.write("a.py", "changed by the person\n")
        self.assertIsNone(self.s.stop())

    def test_a_long_investigation_without_edits_is_held(self):
        self.s.say("por que o painel zerou?")
        for i in range(5):
            self.s.run(f"cat {i}")
        self.assertIsNotNone(self.s.stop())

    def test_a_generated_page_with_the_old_text_is_named_until_opened(self):
        self.s.write("templates/plano.html", "<h1>Mensalidade antiga</h1>\n")
        self.s.write("public/plano.html", "<h1>Mensalidade antiga</h1>\n")
        self.s.commit()
        self.s.say("troca o título")
        self.s.edit("templates/plano.html", "<h1>Mensalidade nova</h1>\n")
        self.assertIn("- public/plano.html (still has `Mensalidade antiga`", self.s.stop())
        self.s.say("e agora?")
        self.s.run("cat public/plano.html")
        self.s.edit("templates/plano.html", "<h1>Mensalidade nova!</h1>\n")
        self.assertNotIn("Places you never opened", self.s.stop())

    def test_names_with_accents_and_ignored_copies_are_seen(self):
        self.s.write(".gitignore", "public\n")
        self.s.write("página.html", "<h1>Mensalidade antiga</h1>\n")
        self.s.write("public/página.html", "<h1>Mensalidade antiga</h1>\n")
        self.s.write("node_modules/x/página.html", "<h1>Mensalidade antiga</h1>\n")
        self.s.commit()
        self.s.say("troca o título")
        self.s.write("página.html", "<h1>Mensalidade nova</h1>\n")
        self.s.run("sed -i s/antiga/nova/ *.html")
        held = self.s.stop()
        self.assertIn("Changed since their last message: página.html\n", held)
        self.assertIn("- public/página.html (still has `Mensalidade antiga`", held)
        self.assertNotIn("node_modules", held)

    def test_another_user_of_a_changed_function_is_named(self):
        self.s.write("valor.py", "def formata_valor(v):\n    return str(v)\n")
        self.s.write("recibo.py", "from valor import formata_valor\n")
        self.s.write("outro.py", "print(1)\n")
        self.s.commit()
        self.s.say("mostra com duas casas")
        self.s.edit("valor.py", "def formata_valor(v):\n    return f'{v:.2f}'\n")
        self.s.commit()
        held = self.s.stop()
        self.assertIn("- recibo.py (uses `formata_valor`", held)
        self.assertNotIn("outro.py", held)

    def test_a_patch_in_another_repository_is_followed(self):
        other = Session(Path(tempfile.mkdtemp(dir=self.temp.name)))
        other.write("a.py", "def total_geral():\n    return 1\n")
        other.write("b.py", "total_geral()\n")
        other.commit()
        self.s.say("corrige lá no outro")
        other.write("a.py", "def total_geral():\n    return 2\n")
        self.s.fire("PostToolUse", tool_name="apply_patch",
                    tool_input={"command": f"*** Begin Patch\n*** Update File: {other.repo}/a.py\n*** End Patch"})
        self.assertIn("- b.py (uses `total_geral`", self.s.stop())

    def test_words_come_back_after_a_compaction_only(self):
        self.s.say("valores sempre sem centavos")
        answer = self.s.fire("SessionStart", source="compact")
        self.assertIn("[1, the current request] valores sempre sem centavos", answer["hookSpecificOutput"]["additionalContext"])
        self.assertIsNone(self.s.fire("SessionStart", source="startup"))
        self.assertEqual(HOOKS["SessionStart"][0]["matcher"], "compact")

    def test_host_notices_are_not_the_persons_words(self):
        self.s.say("faz")
        self.s.say("<task-notification>pronto</task-notification>")
        self.s.edit("a.py", "1\n")
        self.assertNotIn("task-notification", self.s.stop())

    def test_the_check_fits_the_hosts_limit(self):
        for i in range(60):
            self.s.say(f"regra {i} " + "blá " * 400)
        self.s.edit("a.py", "1\n")
        held = self.s.stop()
        self.assertLess(len(held), 8500)
        self.assertIn("regra 59", held)

    def test_it_works_outside_git_and_survives_bad_input(self):
        with tempfile.TemporaryDirectory() as folder:
            plain = Session(Path(folder), git=False)
            plain.say("escreve o texto")
            plain.edit("t.md", "oi\n")
            self.assertIn("escreve o texto", plain.stop())
        self.assertIsNone(self.s.fire("Stop", raw="not json"))
        self.assertIsNone(self.s.fire("Stop", raw="{}"))
        self.assertIsNone(self.s.fire("Stop", raw="[]"))

    def test_a_missing_or_slow_git_does_not_cost_the_check(self):
        spec = importlib.util.spec_from_file_location("rumokit_check", PLUGIN / "hooks/rumokit.py")
        check = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(check)
        check.DATA = self.s.data
        for number, error in enumerate((FileNotFoundError("git"), subprocess.TimeoutExpired("git", 5))):
            shared = {"session_id": f"s-{number}", "cwd": str(self.s.repo)}
            with mock.patch.object(subprocess, "run", side_effect=error):
                check.handle({"hook_event_name": "UserPromptSubmit", "prompt": "arruma o rodapé", **shared})
                check.handle({"hook_event_name": "PostToolUse", "tool_name": "Edit", "tool_input": {"file_path": "a.py"}, **shared})
                self.assertIn("arruma o rodapé", check.handle({"hook_event_name": "Stop", **shared})["reason"])

    def test_the_record_is_private_and_expires(self):
        self.s.say("oi")
        records = self.s.data / "sessions"
        record = next(records.iterdir())
        if os.name != "nt":
            self.assertEqual([p.stat().st_mode & 0o777 for p in (records, record)], [0o700, 0o600])
        for name in ("old.jsonl", "old.owed", "notes.sqlite"):
            (records / name).write_text("")
        (records / "folder.jsonl").mkdir()  # it cannot be deleted as a file, and that must not matter
        for path in records.iterdir():
            if path != record:
                os.utime(path, (time.time() - 40 * 86400,) * 2)
        self.s.fire("UserPromptSubmit", session_id="../../s-2", prompt="oi")
        left = {p.name for p in records.iterdir()}
        self.assertEqual(left, {record.name, "______s-2.jsonl", "notes.sqlite", "folder.jsonl"})


if __name__ == "__main__":
    unittest.main()

"""Each host names its events and fields in its own way. The events here have the shape that we recorded from the host.
Cursor is the exception. Its events follow the public documentation, and nobody has run them in Cursor yet."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

PLUGIN = Path(__file__).resolve().parents[1]
ASKED = "troca o título, sem mexer no rodapé"


def load(name: str) -> dict:
    return json.loads((PLUGIN / name).read_text(encoding="utf-8"))


class HostTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="with space ")
        self.addCleanup(temp.cleanup)
        self.repo, self.data = Path(temp.name) / "my repo", Path(temp.name) / "data"
        self.repo.mkdir()
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        self.page = self.repo / "page.html"
        self.home = Path(temp.name) / "home"
        self.env = {**os.environ, "PLUGIN_DATA": str(self.data), "HOME": str(self.home), "USERPROFILE": str(self.home)}

    def write_page(self):
        self.page.write_text("novo", encoding="utf-8")

    def run_command(self, command, event, cwd=PLUGIN, **env):
        done = subprocess.run(command, shell=isinstance(command, str), input=json.dumps(event), capture_output=True, text=True,
                              encoding="utf-8", cwd=cwd, env={**self.env, **env})
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return json.loads(done.stdout) if done.stdout.strip() else None

    def assertOwnFolder(self):
        """These hosts give no data folder, so the one in the environment is another agent's."""
        self.assertFalse(self.data.exists())
        self.assertTrue(list((self.home / ".rumokit/sessions").glob("*.jsonl")))

    def assertHolds(self, text):
        self.assertIn(ASKED, text)
        self.assertIn("<RUMOKIT_CHECK>", text)
        self.assertIn("Changed since their last message: page.html", text)


@unittest.skipIf(os.name == "nt", "the commands of these hosts are written for a POSIX shell")
class CommandHostTest(HostTest):
    def claude_format(self, file, **shared):
        def fire(name, **fields):
            command = load(file)["hooks"][name][0]["hooks"][0]["command"]
            return self.run_command(command, {"hook_event_name": name, "session_id": "s", **shared, **fields}, self.repo, CLAUDE_PLUGIN_ROOT=str(PLUGIN))
        return fire

    def test_devin(self):
        fire = self.claude_format("hooks/hooks.json", prompt_id="p")
        self.assertIsNone(fire("UserPromptSubmit", prompt=ASKED, source="user"))
        self.write_page()
        self.assertIsNone(fire("PostToolUse", tool_name="edit", tool_input={"file_path": "page.html", "old_string": "a", "new_string": "novo"}))
        answer = fire("Stop", stop_hook_active=False, last_assistant_message="Pronto.")
        self.assertEqual(answer["decision"], "block")
        self.assertHolds(answer["reason"])
        self.assertIsNone(fire("Stop", stop_hook_active=True, last_assistant_message="Conferido."))

    def test_grok(self):
        fire = self.claude_format("hooks/grok.json", cwd=str(self.repo))
        edit = {"tool_name": "write", "tool_input": {"file_path": str(self.page), "content": "novo"}}
        fire("UserPromptSubmit", prompt=ASKED)
        self.write_page()
        self.assertIsNone(fire("PostToolUse", **edit))
        self.assertIsNone(fire("PostCompact"))
        words = fire("PostToolUse", **edit)["hookSpecificOutput"]
        self.assertEqual(words["hookEventName"], "PostToolUse")
        self.assertIn(ASKED, words["additionalContext"])
        self.assertIsNone(fire("PostToolUse", **edit))
        self.assertIsNone(fire("Stop", reason="shutdown", stop_hook_active=False))
        self.assertHolds(fire("Stop", reason="end_turn", stop_hook_active=False)["reason"])

    def antigravity(self, name, **fields):
        entry = load("hooks.json")["rumokit"][name][0]
        event = {"hookEventName": name, "conversationId": "c", "rootConversationId": "c", "cwd": str(self.repo),
                 "workspacePaths": [str(self.repo)], "lastUserInput": ASKED, **fields}
        return self.run_command(entry.get("hooks", [entry])[0]["command"], event)

    def test_antigravity(self):
        edit = {"toolCall": {"id": "1", "name": "edit_file", "args": {"Path": str(self.page), "Target": "a", "Replacement": "novo"}}}
        done = {"terminationReason": "NO_TOOL_CALL", "fullyIdle": True}
        self.assertEqual(self.antigravity("PreInvocation", invocationNum=0), {})
        self.write_page()
        self.assertEqual(self.antigravity("PostToolUse", **edit), {})
        self.assertEqual(self.antigravity("PreInvocation", invocationNum=1), {})
        self.assertEqual(self.antigravity("Stop", continuationActive=False, terminationReason="USER_CANCELED"), {})
        for name, fields in (("PreInvocation", {"invocationNum": 0}), ("PostToolUse", edit), ("Stop", done)):
            self.assertEqual(self.antigravity(name, conversationId="helper", **fields), {})
        answer = self.antigravity("Stop", continuationActive=False, **done)
        self.assertEqual(answer["decision"], "continue")
        self.assertHolds(answer["reason"])
        self.assertEqual(self.antigravity("PreInvocation", invocationNum=2), {})
        self.assertEqual(self.antigravity("Stop", continuationActive=True, **done), {})
        self.antigravity("PreInvocation", invocationNum=0)
        self.antigravity("PostToolUse", **edit)
        self.assertIn("[2, the current request]", self.antigravity("Stop", continuationActive=False, **done)["reason"])

    def test_cursor(self):
        def fire(name, cwd=PLUGIN, **fields):
            event = {"hook_event_name": name, "conversation_id": "c", "generation_id": "g", "workspace_roots": [str(self.repo)], **fields}
            return self.run_command(load("hooks/cursor.json")["hooks"][name][0]["command"], event, cwd, CURSOR_PLUGIN_ROOT=str(PLUGIN))
        edit = {"tool_name": "Shell", "tool_input": {"command": "printf novo > page.html"}, "tool_output": "{}"}
        fire("beforeSubmitPrompt", prompt=ASKED, attachments=[])
        self.write_page()
        self.assertIsNone(fire("postToolUse", **edit))
        fire("preCompact", trigger="auto")
        self.assertIn(ASKED, fire("postToolUse", **edit)["additional_context"])
        self.assertIsNone(fire("stop", self.repo, status="aborted", loop_count=0))
        self.assertHolds(fire("stop", self.repo, status="completed", loop_count=0)["followup_message"])
        self.assertIsNone(fire("stop", self.repo, status="completed", loop_count=1))
        self.assertOwnFolder()


class HermesTest(HostTest):
    def setUp(self):
        super().setUp()
        patch = mock.patch.dict(os.environ, self.env)
        patch.start()
        self.addCleanup(patch.stop)
        spec = importlib.util.spec_from_file_location("rumokit_hermes", PLUGIN / "__init__.py")
        plugin = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(plugin)
        self.hooks = {}
        plugin.register(mock.Mock(register_hook=self.hooks.__setitem__))

    def test_hermes(self):
        listed = (PLUGIN / "plugin.yaml").read_text(encoding="utf-8").split("provides_hooks:\n")[1].split()[1::2]
        self.assertEqual(sorted(self.hooks), sorted(listed))
        self.hooks["pre_llm_call"](session_id="helper", user_message="faz a parte 2", platform="subagent")
        self.assertFalse((self.home / ".rumokit").exists())
        edit = {"tool_name": "write_file", "args": {"path": str(self.page), "content": "novo"}, "result": "ok"}
        self.assertIsNone(self.hooks["pre_llm_call"](session_id="a", user_message=ASKED, platform="cli"))
        self.write_page()
        self.assertIsNone(self.hooks["transform_tool_result"](session_id="a", **edit))
        self.hooks["post_compaction"](session_id="b", old_session_id="a", kind="compress")
        result = self.hooks["transform_tool_result"](session_id="b", **edit)
        self.assertTrue(result.startswith("ok\n\n"))
        self.assertIn(ASKED, result)
        self.assertIsNone(self.hooks["pre_verify"](session_id="b", platform="subagent", attempt=0))
        answer = self.hooks["pre_verify"](session_id="b", platform="cli", attempt=0)
        self.assertEqual(answer["decision"], "block")
        self.assertHolds(answer["reason"])
        self.assertIsNone(self.hooks["pre_verify"](session_id="b", platform="cli", attempt=1))
        self.assertOwnFolder()


@unittest.skipUnless(shutil.which("node"), "OpenCode plugins are JavaScript")
class OpenCodeTest(HostTest):
    SCRIPT = """
import { writeFileSync } from "node:fs"
import { RumoKit } from %s
const [asked, page, directory] = process.argv.slice(1), sent = []
const client = { session: {
  get: async ({ path }) => ({ data: { parentID: path.id === "child" ? "s" : undefined } }),
  promptAsync: async ({ path, body }) => { sent.push([path.id, body]) } } }
const hooks = await RumoKit({ client, directory })
const edit = async (sessionID) => {
  writeFileSync(page, "novo")
  const output = { output: "ok" }
  await hooks["tool.execute.after"]({ tool: "write", sessionID, args: { filePath: page, content: "novo" } }, output)
  return output.output
}
const event = (type, sessionID) => hooks.event({ event: { type, properties: { sessionID } } })
const message = { agent: "plan", model: { providerID: "p", modelID: "m" } }
for (const id of ["s", "child", "stopped"]) await hooks["chat.message"]({ sessionID: id, variant: "high" }, { message, parts: [{ type: "text", text: asked }] })
const before = await edit("s")
await event("session.compacted", "s")
const after = await edit("s")
await edit("child")
await edit("stopped")
await event("session.error", "stopped")
for (const id of ["child", "stopped", "s", "s"]) await event("session.idle", id)
console.log(JSON.stringify({ before, after, sent }))
"""

    def test_opencode(self):
        entry = PLUGIN / load("package.json")["main"]
        command = ["node", "--input-type=module", "-e", self.SCRIPT % json.dumps(entry.as_uri()), ASKED, str(self.page), str(self.repo)]
        seen = self.run_command(command, {})
        self.assertEqual(seen["before"], "ok")
        self.assertIn(ASKED, seen["after"])
        self.assertEqual([session for session, _ in seen["sent"]], ["s"])
        body = seen["sent"][0][1]
        self.assertEqual((body["agent"], body["model"], body["variant"]), ("plan", {"providerID": "p", "modelID": "m"}, "high"))
        self.assertTrue(body["parts"][0]["synthetic"])
        self.assertHolds(body["parts"][0]["text"])
        self.assertOwnFolder()


if __name__ == "__main__":
    unittest.main()

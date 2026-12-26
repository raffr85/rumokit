from __future__ import annotations

import json
import re
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from tools.build import CATALOGS, FILES, MANIFESTS, build

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = [*ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md")]
EVENTS = ("PostToolUse", "SessionStart", "Stop", "UserPromptSubmit")


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def anchors(document: Path) -> set:
    found = set()
    for heading in re.findall(r"^#+ (.+)$", document.read_text(encoding="utf-8"), re.MULTILINE):
        found.add(re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-"))
    return found


class PackageTest(unittest.TestCase):
    def test_manifests_and_docs_name_one_version(self) -> None:
        versions = {load(ROOT / name)["version"] for name in (*MANIFESTS, "package.json")}
        versions |= set(re.findall(r"^version: (.+)$", (ROOT / "plugin.yaml").read_text(encoding="utf-8"), re.MULTILINE))
        self.assertEqual(len(versions), 1)
        version = versions.pop()
        for name in MANIFESTS:
            self.assertTrue(load(ROOT / name)["homepage"].endswith(f"/tree/v{version}#readme"))
        install = (ROOT / "docs/INSTALL.md").read_text(encoding="utf-8")
        self.assertTrue(install.startswith(f"# Install RumoKit v{version}\n"))
        self.assertEqual(set(re.findall(r"rumokit-(\d+\.\d+\.\d+)\.zip", install)), {version})
        self.assertEqual(set(re.findall(r"/releases/download/v([^/]+)/", install)), {version})
        changes = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^## (\S+)", changes, re.MULTILINE)[0], version)

    def test_the_package_has_the_plugin_and_nothing_else(self) -> None:
        with tempfile.TemporaryDirectory(prefix="plugin folder ") as folder:
            package = Path(folder) / "package"
            build(package)
            found = {p.relative_to(package).as_posix() for p in package.rglob("*") if p.is_file()}
            self.assertEqual(found, {*FILES, "README.md"})
            for name in FILES:
                self.assertEqual((package / name).read_bytes(), (ROOT / name).read_bytes(), name)
            with self.assertRaises(FileExistsError):
                build(package)

    def test_package_readme_links_work_outside_the_repository(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            package = Path(folder) / "package"
            build(package)
            version = load(ROOT / MANIFESTS[0])["version"]
            links = re.findall(r"\]\(([^)]+)\)", (package / "README.md").read_text(encoding="utf-8"))
            self.assertTrue(all(link.startswith(("https://", "#")) for link in links), links)
            own = [link.split(f"/blob/v{version}/")[1] for link in links if f"/blob/v{version}/" in link]
            self.assertIn("docs/INSTALL.md#check-that-it-works", own)
            for link in own:
                self.assertTrue((ROOT / link.split("#")[0]).is_file(), link)

    def test_catalogs_resolve_to_this_plugin(self) -> None:
        for name in CATALOGS:
            catalog = load(ROOT / name)
            self.assertEqual([p["name"] for p in catalog["plugins"]], ["rumokit"])
            source = catalog["plugins"][0]["source"]
            path = source if isinstance(source, str) else source["path"]
            self.assertEqual((ROOT / path).resolve(), ROOT)

    def test_every_event_runs_the_one_script(self) -> None:
        hooks = load(ROOT / "hooks/hooks.json")["hooks"]
        self.assertEqual(sorted(hooks), sorted(EVENTS))
        for event in EVENTS:
            self.assertEqual([len(group["hooks"]) for group in hooks[event]], [1])
            entry = hooks[event][0]["hooks"][0]
            self.assertIn('"${CLAUDE_PLUGIN_ROOT}/hooks/rumokit.py"', entry["command"])
            self.assertIn('"${CLAUDE_PLUGIN_ROOT}\\hooks\\rumokit.py"', entry["commandWindows"])
        grok = load(ROOT / "hooks/grok.json")["hooks"]
        self.assertEqual({**grok, "SessionStart": hooks["SessionStart"]}, {**hooks, "PostCompact": grok["PostCompact"]})

    def test_nothing_shadows_hook_discovery(self) -> None:
        # Codex skips hooks/hooks.json when a root manifest exists.
        self.assertFalse((ROOT / "plugin.json").exists())


class DocumentTest(unittest.TestCase):
    def test_local_links_resolve(self) -> None:
        for document in PUBLIC:
            for target in re.findall(r"\]\(([^)\s]+)\)", document.read_text(encoding="utf-8")):
                link = urlsplit(target)
                if link.scheme or link.netloc:
                    continue
                with self.subTest(document=document.name, target=target):
                    resolved = (document.parent / unquote(link.path)).resolve() if link.path else document
                    self.assertTrue(resolved.is_relative_to(ROOT) and resolved.exists())
                    if link.fragment:
                        self.assertIn(link.fragment, anchors(resolved))

    def test_design_quotes_the_check_that_ships(self) -> None:
        source = (ROOT / "hooks/rumokit.py").read_text(encoding="utf-8")
        check = source.split('CHECK = """', 1)[1].split('"""', 1)[0]
        quoted = (ROOT / "docs/DESIGN.md").read_text(encoding="utf-8").split("```text\n", 1)[1].split("\n```", 1)[0]
        self.assertEqual(quoted, check)

    def test_public_text_has_no_unfinished_marks(self) -> None:
        for document in PUBLIC:
            with self.subTest(document=document.name):
                self.assertEqual(re.findall(r"TODO|TBD|PENDING_RESULT", document.read_text(encoding="utf-8")), [])


if __name__ == "__main__":
    unittest.main()

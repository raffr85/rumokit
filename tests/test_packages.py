import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from tools.build import build


ROOT = Path(__file__).resolve().parents[1]


class LocalPackagingTest(unittest.TestCase):
    def test_standalone_profiles_load_the_same_core(self):
        original = (ROOT / "skills/use-rumokit/SKILL.md").read_text().rstrip()
        guides = ROOT / "skills"
        with tempfile.TemporaryDirectory(prefix="plugin package ") as folder:
            for full in (False, True):
                plugin = Path(folder) / ("complete pack" if full else "core")
                build(plugin, specialists=full)
                expected = guides if full else guides / "use-rumokit"
                self.assertEqual(
                    {p.relative_to(plugin).as_posix(): p.read_bytes()
                     for p in (plugin / "skills").rglob("*") if p.is_file()},
                    {p.relative_to(ROOT).as_posix(): p.read_bytes()
                     for p in expected.rglob("*.md")})
                entry = plugin / "hooks/session-start"
                out = subprocess.check_output([str(entry)], cwd=folder,
                                              env={"PATH": os.environ["PATH"]})
                self.assertEqual(json.loads(out)["hookSpecificOutput"]["additionalContext"],
                                 f"<RUMOKIT_BOOTSTRAP>\n{original}\n</RUMOKIT_BOOTSTRAP>")
                for manifest in (".codex-plugin", ".claude-plugin"):
                    info = json.loads((plugin / manifest / "plugin.json").read_text())
                    self.assertEqual((info["name"], info["version"]),
                                     ("rumokit", "2.3.0-beta.1"))
                for marketplace in (".agents/plugins", ".claude-plugin"):
                    data = json.loads((plugin / marketplace / "marketplace.json").read_text())
                    self.assertEqual([item["name"] for item in data["plugins"]], ["rumokit"])
                self.assertFalse((plugin / "integrations").exists())
                with self.assertRaises(FileExistsError):
                    build(plugin)

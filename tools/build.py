"""Build the folder that a release ships.

    python3 tools/build.py DEST

It never installs a plugin or starts a host.
"""
import argparse
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = tuple(f".{host}-plugin/plugin.json" for host in ("claude", "codex", "devin", "grok", "antigravity", "cursor"))
CATALOGS = (".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json", ".grok-plugin/marketplace.json")
HOOKS = ("hooks/hooks.json", "hooks/grok.json", "hooks/cursor.json", "hooks.json")  # Antigravity reads the root one.
ADAPTERS = ("plugin.yaml", "__init__.py", "package.json", "hosts/opencode.js")  # Hermes Agent, then OpenCode.
FILES = ("LICENSE", "assets/icon.png", "hooks/rumokit.py", *HOOKS, *ADAPTERS, *MANIFESTS, *CATALOGS)


def package_readme() -> str:
    """The package has no docs folder, so its README links to this version on GitHub."""
    manifest = json.loads((ROOT / MANIFESTS[0]).read_text(encoding="utf-8"))
    base = f"{manifest['repository']}/blob/v{manifest['version']}/"
    return re.sub(r"\]\((?!https?://|#)", f"]({base}", (ROOT / "README.md").read_text(encoding="utf-8"))


def build(destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=False)
    for name in FILES:
        source = ROOT / name
        if source.resolve(strict=True) != source:
            raise ValueError("expected regular package files")
        out = destination / name
        out.parent.mkdir(exist_ok=True, parents=True)
        shutil.copy2(source, out)
    # Bytes keep LF on Windows too. Python 3.9 has no newline option in write_text.
    (destination / "README.md").write_bytes(package_readme().encode("utf-8"))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("destination", type=Path, help="New directory for the local package")
    build(cli.parse_args().destination)

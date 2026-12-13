"""Build a local single-plugin directory. Does not install or invoke any host."""
import argparse
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]


def build(destination: Path, *, specialists: bool = False) -> None:
    files = [
        "LICENSE", "hooks/hooks.json", "hooks/session-start",
        ".codex-plugin/plugin.json", ".claude-plugin/plugin.json",
        ".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json",
    ]
    skills = ROOT / "skills"
    if not specialists:
        skills = skills / "use-rumokit"
    files.extend(str(p.relative_to(ROOT)) for p in sorted(skills.rglob("*.md")))
    destination.mkdir(parents=True, exist_ok=False)
    for name in files:
        source = ROOT / name
        if source.resolve(strict=True) != source:
            raise ValueError("expected regular package files")
        out = destination / name
        out.parent.mkdir(exist_ok=True, parents=True)
        if name == ".agents/plugins/marketplace.json":
            data = json.loads(source.read_text())
            data["plugins"] = [p for p in data["plugins"] if p["name"] == "rumokit"]
        elif name.endswith("/plugin.json") and not specialists:
            data = json.loads(source.read_text())
            data["description"] = "RumoKit Direct checks consequential decisions and the delivered result against user intent."
            ui = data.get("interface", data)
            ui["displayName"] = "RumoKit Direct Core (beta)"
            if "interface" in data:
                ui["longDescription"] = data["description"]
                ui["capabilities"] = ["Intent and decision authority", "Outcome verification"]
        else:
            shutil.copy2(source, out)
            continue
        out.write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("destination", type=Path, help="New directory for the local package")
    cli.add_argument("--specialists", action="store_true", help="Include all optional guides")
    args = cli.parse_args()
    build(args.destination, specialists=args.specialists)

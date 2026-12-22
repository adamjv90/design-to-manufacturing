"""Check this single-skill marketplace with the standard library."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parent
name = "design-to-manufacturing"
market = "cad-workflows"
catalog = Path(".agents/plugins/marketplace.json")
folder = Path("plugins") / name
manifest = folder / "plugin.json"
skill = folder / "skills" / name / "SKILL.md"

def check(condition, reason):
    if not condition:
        raise SystemExit(reason)

def discover(executable):
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp).resolve()
        (home / ".codex").mkdir()
        for path in (catalog, manifest, skill):
            (home / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / path, home / path)
        result = subprocess.run(
            [executable, "plugin", "list", "--available", "--marketplace", market, "--json"],
            cwd=home, env=dict(os.environ, HOME=str(home), CODEX_HOME=str(home / ".codex")),
            check=True, capture_output=True, text=True, timeout=45)
        entries = json.loads(result.stdout)["available"]
        check(any(item["pluginId"] == name + "@" + market and
                  item["version"] == plugin["version"] and
                  Path(item["source"]["path"]).resolve() == home / folder
                  for item in entries), "Catalog discovery failed")
        print("Codex discovered", name, plugin["version"])

parser = argparse.ArgumentParser()
parser.add_argument("--codex", help="Path to an existing Codex CLI")
args = parser.parse_args()
for path in (catalog, manifest, skill):
    check((root / path).resolve() == root / path, "Unexpected symbolic link")
data = json.loads((root / catalog).read_text())
entry, = data["plugins"]
plugin = json.loads((root / manifest).read_text())
check(data["name"] == market and entry["name"] == plugin["name"] == name, "Identity mismatch")
check(entry["source"] == {"source":"local", "path":"./" + folder.as_posix()}, "Wrong source")
check(entry["policy"] == {"installation":"AVAILABLE","authentication":"ON_USE"}
      and entry["category"] == "Productivity", "Unexpected marketplace policy")
check(re.fullmatch(r"\d+\.\d+\.\d+", plugin["version"]) and plugin["description"], "Check manifest")
header, body = (root / skill).read_text().split("\n---\n", 1)
check(header.startswith("---\nname: " + name + "\ndescription: ") and body.strip(), "Check skill")
print("Package checks passed", plugin["version"])
if args.codex:
    discover(args.codex)

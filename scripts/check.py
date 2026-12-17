"""Check the skill is valid and every version number agrees, then build dist/powerful-thinking.skill.

Usage: python scripts/check.py [--tag vX.Y.Z]
"""
import json, re, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "powerful-thinking"
errors = []

text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
if not m:
    sys.exit("SKILL.md: missing YAML frontmatter")
front = m.group(1)

def field(name):
    f = re.search(rf"^\s*{name}:\s*\"?(.*?)\"?\s*$", front, re.M)
    return f.group(1) if f else None

name, desc, version = field("name"), field("description"), field("version")
if name != SKILL_DIR.name:
    errors.append(f"SKILL.md name '{name}' must match folder '{SKILL_DIR.name}'")
if not desc or len(desc) > 1024:
    errors.append("SKILL.md description must exist and be at most 1024 characters")
if not version:
    errors.append("SKILL.md metadata.version missing")

plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
versions = {"SKILL.md": version, "plugin.json": plugin.get("version"),
            "marketplace.json": market["plugins"][0].get("version")}
if len(set(versions.values())) != 1:
    errors.append(f"versions disagree: {versions}")

if "--tag" in sys.argv:
    tag = sys.argv[sys.argv.index("--tag") + 1]
    if tag.lstrip("v") != version:
        errors.append(f"tag {tag} does not match version {version}")

for ref in re.findall(r"references/[\w.-]+\.md", text):
    if not (SKILL_DIR / ref).exists():
        errors.append(f"SKILL.md links to missing file {ref}")

if errors:
    sys.exit("\n".join("ERROR: " + e for e in errors))

out = ROOT / "dist" / "powerful-thinking.skill"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(SKILL_DIR.rglob("*")):
        if f.is_file() and f.name != ".DS_Store":
            z.write(f, f.relative_to(SKILL_DIR.parent))
print(f"OK: version {version}, built {out.relative_to(ROOT)}")

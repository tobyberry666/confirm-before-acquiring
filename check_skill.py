"""Check documentation structure without loading or running a skill."""
from pathlib import Path

root = Path(__file__).resolve().parent
text = (root / "SKILL.md").read_text(encoding="utf-8")
parts = text.split("---\n", 2)
if len(parts) != 3 or parts[0]:
    raise SystemExit("Invalid metadata delimiters")
metadata = dict(line.split(": ", 1) for line in parts[1].splitlines() if ": " in line)
if metadata.get("name") != "confirm-before-acquiring" or not metadata.get("description", "").strip():
    raise SystemExit("Invalid skill metadata")
required = ['## Scope', '## The Gate Function', '## Confirmation Template', 'NO DOWNLOAD', 'This rule does NOT cover:']
for marker in required:
    if marker not in parts[2]:
        raise SystemExit("Missing section or rule: " + marker)
if not (root / "README.md").read_text(encoding="utf-8").strip():
    raise SystemExit("Missing documentation")
print("OK: metadata, README and", len(required), "rule markers")

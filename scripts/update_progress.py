"""Update only the automatic progress section in README.md."""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = 500
START = "<!-- PYTHON500_PROGRESS_START -->"
END = "<!-- PYTHON500_PROGRESS_END -->"
PATTERN = re.compile(r"Q([0-9]{3})(?:_[^/]+)?\.py")

# Count tracked solution files only; ignore duplicates and IDs outside 1–500.
tracked = subprocess.check_output(
    ["git", "ls-files", "-z"], cwd=ROOT
).split(b"\0")

numbers = set()
for raw_path in tracked:
    if not raw_path:
        continue
    path = Path(raw_path.decode("utf-8", errors="surrogateescape"))
    match = PATTERN.fullmatch(path.name)
    if match and (ROOT / path).is_file():
        number = int(match.group(1))
        if 1 <= number <= TARGET:
            numbers.add(number)

solved = len(numbers)
remaining = TARGET - solved
percent = solved / TARGET * 100
filled = solved * 25 // TARGET
bar = "█" * filled + "░" * (25 - filled)

section = f"""{START}

## 🐍 Python 500 — Progress

| Solved | Remaining | Target | Progress |
| :---: | :---: | :---: | :---: |
| **{solved}** | **{remaining}** | **{TARGET}** | **{percent:.1f}%** |

`{bar}` **{solved}/{TARGET}**

{END}"""

readme = ROOT / "README.md"
original = readme.read_bytes()
newline = b"\r\n" if b"\r\n" in original else b"\n"
block = section.encode("utf-8").replace(b"\n", newline)
start = START.encode()
end = END.encode()

if start not in original and end not in original:
    # Add a section without replacing any existing README content.
    updated = original + newline * 2 + block + newline
elif original.count(start) == original.count(end) == 1:
    left = original.index(start)
    right = original.index(end)
    if right < left:
        raise ValueError("README progress markers are in reverse order.")
    updated = original[:left] + block + original[right + len(end):]
else:
    raise ValueError("README progress markers are missing or duplicated.")

if updated != original:
    readme.write_bytes(updated)

print(f"Solved: {solved}/{TARGET} | Remaining: {remaining} | Progress: {percent:.1f}%")

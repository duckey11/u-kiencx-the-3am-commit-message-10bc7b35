import os

ENTRY = "fix: reverted my 2am fix at 3am, restored my 1am bug, git blame still says you did it"

assert 1 <= len(ENTRY) <= 139, f"entry length {len(ENTRY)} out of bounds"
assert "\n" not in ENTRY and "\r" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

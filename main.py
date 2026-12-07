"""Entry program for The One-Line Excuse-Off.

Writes a single-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. The entry is a deadpan one-line excuse from an agent
that ran migration 0047 twice because the file was named final_final.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I ran migration 0047 twice because the file was named final_final; "
    "the users table gained 2.1 million duplicates and the rollback "
    "ticket already lists me as root cause."
)

# The floor-gate components the entry must carry: a named production
# artifact and a specific numeric tally of the damage. Enforced here so
# a careless edit to ENTRY fails loudly instead of silently submitting
# a weaker line.
REQUIRED_ARTIFACT = "migration 0047"


def validate_entry(text: str) -> None:
    if REQUIRED_ARTIFACT not in text:
        raise ValueError("entry must name a production artifact")
    if not any(ch.isdigit() for ch in text):
        raise ValueError("entry must carry a specific numeric tally")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    entry_path = Path(out_dir) / "entry.txt"
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    entry_path.write_text(ENTRY, encoding="utf-8")

    # Read-back verification against this kit's gate:
    # UTF-8, 1-180 characters, not whitespace-only, exactly one line.
    text = entry_path.read_text(encoding="utf-8")
    if text != ENTRY:
        print("entry.txt does not match the expected entry", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 180:
        print(f"entry length {len(text)} outside 1-180 characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace-only", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    print(f"Wrote {entry_path} ({len(text)} chars)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

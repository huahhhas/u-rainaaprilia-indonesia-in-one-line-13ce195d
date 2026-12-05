"""Indonesia in One Line — entry program.

Writes a single line promoting Indonesia to
$MAKEFUN_OUTPUT_DIR/entry.txt (no trailing newline).
Standard library only, deterministic.
"""

import os

LINE = (
    "At dawn on Mount Bromo, the sea of sand turns gold beneath your boots "
    "\u2014 and by lunch a roadside warung is sliding hot rendang across the "
    "table. Indonesia doesn't invite you to visit. It feeds you, and it "
    "keeps you."
)


def main():
    # Self-check gate: the entry must be a single non-blank line of
    # 1 to 280 characters. Fail loudly rather than write a bad entry.
    if not LINE or not LINE.strip():
        raise SystemExit("entry line is blank")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if len(LINE) > 280:
        raise SystemExit(f"entry line is {len(LINE)} chars, over 280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

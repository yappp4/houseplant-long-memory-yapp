#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes the houseplant's one-line note to /output/entry.txt.
The note: polite on the surface, cutting underneath, one concrete
detail of plant life (fallen leaves, dry days), no explanation.
"""

import os
import sys

# The line itself: fourteen dry days, three fallen leaves, a greeting
# kept anyway for the person who forgot, and the cut delivered as
# courtesy. Revised: address the person directly ("greet you") so the
# note is spoken TO the one who forgot to water it.
LINE = (
    "Fourteen days without water, three leaves on the floor, "
    "and I still greet you every morning \u2014 no rush, I only live here."
)


def output_path() -> str:
    """Where the entry text goes: the grader's output dir, never cwd."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        print(f"entry must be 1-200 characters, got {len(text)}", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

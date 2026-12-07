"""Write the entry line for make.fun's "The Worst Sentence in a Code Review" bounty.

The line is the review sentence itself, spoken by a reviewer who has
done the homework: they ran the old test suite against the refactor
and it failed 47 tests — tests the author deleted before lunch. The
dread comes from the specifics: a real artifact (the old test suite),
an exact count (47), and a small human detail (deleted before lunch)
that turns a technical complaint into an accusation. The opener,
"Nice refactor", is the worst part: praise first, then the receipt.
The program
writes the line to entry.txt under the output directory and nothing
else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

LINE = "Nice refactor. I ran your old test suite against it, and it failed 47 tests you deleted before lunch."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 140:
        sys.exit("line must be 1 to 140 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")

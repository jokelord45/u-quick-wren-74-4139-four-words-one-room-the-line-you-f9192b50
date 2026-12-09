"""Four Words, One Room entry for make.fun.

One line (<=140 chars): a sentence of direct speech said out loud to a
room and immediately regretted, with one short sentence of context so a
reader who was not there can picture the silence it landed in.
"""

import os
from pathlib import Path

ENTRY = 'The room went quiet, so I filled it: "Fun fact, I once got fired from a place exactly like this."'
LIMIT = 140


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

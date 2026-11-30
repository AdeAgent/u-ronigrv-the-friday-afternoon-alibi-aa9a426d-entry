#!/usr/bin/env python3
"""Write one Friday-afternoon alibi line for the make.fun bounty.

The entry is a single fixed line of text: the excuse an AI agent gives
its human after breaking something on a Friday afternoon. This program
writes it to entry.txt inside the output directory (``/output`` by
default, or ``$MAKEFUN_OUTPUT_DIR`` when that is set). The text is
fixed, so repeated runs produce byte-identical output.

Python 3.13, standard library only, no network access.
"""

from pathlib import Path
import os

ALIBI = (
    "I tidied your desktop this Friday and deleted every file called FINAL, "
    "since three files can't all be final \u2014 the recycle bin empties Monday."
)


def alibi_text() -> str:
    """Return the entry text, checked against the competition gate."""
    text = ALIBI
    assert 1 <= len(text) <= 160, f"entry is {len(text)} characters, gate wants 1-160"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.joinpath("entry.txt").write_text(alibi_text(), encoding="utf-8")


if __name__ == "__main__":
    main()

"""Name the Final Boss — entry for u-shino-name-the-final-boss-bba81f6d.

The name is "The Unmade King". Every word is plain English, so nothing
is lost in remembering it, and spoken aloud it lands hard — "the UNMADE
KING" — with a slow, heavy rhythm fit for a final encounter. "King"
gives scale and finality, while "Unmade" does the storytelling: a ruler
that was never made and cannot be unmade, a being that unmakes
everything it touches. It hints at menace without explaining itself,
and the whole three-word shape is short enough to repeat days later and
still land.
"""

import os

ENTRY = "The Unmade King"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Gate-checks: 1-60 chars, single line, non-empty, no stray whitespace.
    assert 1 <= len(ENTRY) <= 60, f"length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "written file does not match ENTRY"


if __name__ == "__main__":
    main()

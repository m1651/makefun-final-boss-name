"""Name the Final Boss -- entry program.

ENTRY is the name of the final boss: "Verdict Unmade".

Why it works as a final-boss name:

* Epic spoken aloud. "Verdict Unmade" lands as two hammer blows -- hard
  consonants (V, R, D, T, M) and a short, punchy cadence, the way a last
  encounter's title should sound when announced.
* Memorable. Two words, one paradox: the final judgment, undone. A player
  can repeat it days later and it still lands.
* Fits a final boss. A verdict is the last word, and this boss unmakes
  even that -- a power beyond final judgment, hinting at the unmaking of
  the world itself. Scale and menace, without explaining itself.
* Fresh. "Verdict" is not a standard fantasy boss word, and "unmade" is
  not standard boss vocabulary either; the pairing borrows its weight from
  the courtroom and from undoing, not from familiar fantasy name parts.

The program writes the name -- and nothing else -- to /output/entry.txt,
then gate-checks its own output the way the competition gate does.
"""

import os

ENTRY = "Verdict Unmade"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Gate checks: 1-60 characters, no newline, not only whitespace,
    # no surrounding whitespace, and the file round-trips exactly.
    assert 1 <= len(ENTRY) <= 60, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must not contain a newline"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must have no surrounding whitespace"
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "output file does not match ENTRY"

    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}: {ENTRY!r}")


if __name__ == "__main__":
    main()

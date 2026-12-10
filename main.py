"""Entry program for the funniest late-excuse bounty.

The harness runs this file and reads the excuse from
/output/entry.txt: one line, at most 200 characters, blaming
nobody but the speaker's own suspicious competence.
"""

from pathlib import Path

EXCUSE = (
    "I tried to leave early, got suspicious of my own competence, "
    "and sat on my bed for 20 minutes to double-check."
)

OUTPUT_FILE = Path("/output/entry.txt")


def write_entry() -> None:
    # Gate: 1 to 200 characters, one line only.
    assert 1 <= len(EXCUSE) <= 200
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()

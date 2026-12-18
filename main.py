#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

The entry is a polished App Store-style description for a fictional
late-excuse app, embedding a specific funny excuse as its example.
Standard library only; deterministic output.
"""

import os
import stat

ENTRY_TEXT = (
    "ExcuseMe! turns panic into a polished alibi in one tap: pick your "
    "boss type \u2014 stern, chill, or detail-obsessed \u2014 choose traffic, "
    "weather, or tech trouble, and get a believable excuse timed to your "
    "commute, ready to copy into Slack or text. Its believability meter "
    "scores every line and flags repeats, like today's favorite: 'My "
    "alarm clock filed for unemployment and took my motivation as "
    "severance.' Download ExcuseMe! and be charmingly late, not just late."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(text: str, output_path: str) -> None:
    """Write *text* plus a trailing newline to *output_path* as UTF-8.

    Creates the parent directory if needed and sets the file mode to
    0644 so the entry is readable regardless of the process umask.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> None:
    write_entry(ENTRY_TEXT, OUTPUT_PATH)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one line: an excuse for forgetting a birthday.

The entry was chosen by a blind head-to-head tournament over eight
different angles (see TOURNAMENT.md), then revised and re-judged
against the runner-up. Deterministic, standard library only, no
network access.
"""

import os
import tempfile
from pathlib import Path

# Revised tournament winner: the concrete "three typing dots" image
# replaces the vaguer "you were typing", and "quietly expired" gives
# the politeness a sharper, more final payoff than "ended".
ENTRY = (
    "I opened our chat to wish you happy birthday, saw the three "
    "typing dots, and waited so politely that your birthday "
    "quietly expired."
)


def output_dir() -> Path:
    """Resolve the output directory from the environment."""
    return Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )


def main() -> None:
    # Gate self-check: exactly one non-empty line, at most 200 chars.
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"

    # Write atomically: temp file in the same directory, mode 0644
    # set before the rename, no trailing newline in the payload.
    fd, tmp_name = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()

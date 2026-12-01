#!/usr/bin/env python3
"""One changelog line for a 365-day meditation streak.

The entry program for make.fun's "Release Notes From Real Life":
it drops a single release-note line about an everyday habit into
the output directory the harness points at, then stops.

No network, no clock, no randomness, no third-party code — the
standard library is the whole dependency list, and the output is
the same byte for byte on every run.
"""

import os

# The line itself, kept as three readable fragments so the version,
# the setup and the punch each sit on their own line of source.
_VERSION = "v365.0.0"
_SETUP = "365-day meditation streak complete;"
_PUNCH = "user still lost their temper in traffic in 4 seconds flat."

LINE = " ".join((_VERSION, "\u2014", _SETUP, _PUNCH))


def entry_path() -> str:
    """Where the line goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def write_entry() -> None:
    """Validate the line, then write it with world-readable mode."""
    stripped = LINE.strip()
    if not stripped:
        raise ValueError("entry line must not be blank")
    if stripped != LINE:
        raise ValueError("entry line must not start or end with whitespace")
    if len(LINE) > 160:
        raise ValueError("entry line must be at most 160 characters")
    if len(LINE.encode("utf-8")) > 160:
        raise ValueError("entry line must be at most 160 UTF-8 bytes")
    path = entry_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # The grader collects outputs as another user: leave the file
    # readable by everyone, and never touch the output directory.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    write_entry()

#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry (v2).

Writes one changelog line for an everyday human habit to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, deterministic, no network, no clock, no randomness.
"""

import os

LINE = (
    "v365.0.0 \u2014 365-day meditation streak complete; "
    "user still lost their temper in traffic in 4 seconds flat."
)


def main() -> None:
    # The sealed scorer only accepts 1-160 UTF-8 chars of non-blank text.
    # Guard the character count and that the line encodes as clean UTF-8.
    text = LINE.strip()
    if not text or len(LINE) > 160:
        raise ValueError("entry line must be 1-160 non-blank characters")
    LINE.encode("utf-8")  # raises if the line is not valid UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

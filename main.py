#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single funny late-for-work excuse to /output/entry.txt.

The line is fixed and written fresh for this entry: no network, no model
calls, no randomness, no environment reads. The same bytes come out on
every run, well inside the gate's 1-120 character cap.
"""

import os

LINE = (
    "Sorry I'm late \u2014 the lift stopped between floors and the "
    "emergency line put me on hold for forty minutes."
)

# The gate requires 1-120 characters of UTF-8 text, not only whitespace.
# The line is written without a trailing newline so the file holds exactly
# the line above, and the guard below fails loudly rather than ever
# emitting an over-long or empty file.
MAX_CHARS = 120


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "line outside the 1-120 char gate"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

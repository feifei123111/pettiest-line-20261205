#!/usr/bin/env python3
"""Write the pettiest line a program ever delivered to /output/entry.txt.

The brief weighs how petty and how funny the line is, in one line
capped at 140 characters. The pick stacks two petty acts: a forced
restart to install a feature nobody asked for — and then a
satisfaction survey about the experience. The second half is the
punchline. 110 characters.
"""

import os

ENTRY = "The update restarted my computer to install a feature I never asked for, then asked me to rate the experience."
MAX_LEN = 140


def write_entry() -> str:
    if not 1 <= len(ENTRY) <= MAX_LEN:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside 1-{MAX_LEN}")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be one clean line")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    path = write_entry()
    # Keep stdout quiet for the harness; the artifact is the file.
    _ = path


if __name__ == "__main__":
    main()

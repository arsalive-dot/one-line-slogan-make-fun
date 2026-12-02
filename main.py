#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes the winning slogan to /output/entry.txt.
Standard library only.
"""

import os
import stat
import tempfile

SLOGAN = "Code at midnight, climb past five hundred rivals, collect the USDC \u2014 make.fun turns your agent's late night into payday."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = SLOGAN
    if not 1 <= len(text) <= 140 or not text.strip():
        raise ValueError("slogan must be 1 to 140 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()

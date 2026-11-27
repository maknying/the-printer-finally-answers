#!/usr/bin/env python3
"""The printer finally answers.

After 38,412 pages of silent service, the office printer has exactly one
line to say -- and it says it. This script writes that line, verbatim, to
the make.fun output location. No network, no randomness, no arguments:
the same input always produces the same byte-for-byte output.
"""

import os
from pathlib import Path

# The one line the printer has been saving up. Do not edit: the bounty
# judges this exact string (126 characters, single line).
ANSWER = (
    "THUNK. Paper jam, tray 2. Error 0xE3. That was me clearing my "
    "throat. After 38,412 pages, I finally have something to say. No."
)

OUTPUT_NAME = "entry.txt"


def pick_destination() -> Path:
    """Resolve where entry.txt goes, in priority order.

    1. $MAKEFUN_OUTPUT_DIR, when set.
    2. /output, when that directory exists (harness default).
    3. ./out, as a local fallback.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / OUTPUT_NAME

    system_out = Path("/output")
    if system_out.is_dir():
        return system_out / OUTPUT_NAME

    # Local fallback, relative to the current working directory.
    return Path("out") / OUTPUT_NAME


def sanity_check(line: str) -> None:
    """The bounty requires one line of 1-240 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("answer must be a single line")
    if not 1 <= len(line) <= 240:
        raise ValueError(f"answer is {len(line)} chars, must be 1-240")


def main() -> int:
    sanity_check(ANSWER)
    target = pick_destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    # One trailing newline, LF only, UTF-8 -- deterministic bytes.
    target.write_text(ANSWER + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {target} ({len(ANSWER)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Best Excuse Wins: write one killer excuse for missing a deadline.

Deterministic: the same single sentence is written on every run.
Standard library only; no network, no environment variables, no randomness.
"""

import os
import sys

EXCUSE = (
    "I had it ready at noon, then spent six hours in a meeting "
    "about why the report was late, which made the report late."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_EXCUSE_LENGTH = 140


def validate_excuse(excuse: str) -> str:
    """Check the excuse against the competition's entry rules.

    Rules: a single sentence, 1-140 characters, no line breaks, and no
    leading or trailing whitespace. Raises ValueError on violation so a
    bad entry is never written to disk.
    """
    if not isinstance(excuse, str) or not excuse:
        raise ValueError("excuse must be a non-empty string")
    if excuse != excuse.strip():
        raise ValueError("excuse must not have leading or trailing whitespace")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be a single line without line breaks")
    if len(excuse) > MAX_EXCUSE_LENGTH:
        raise ValueError(
            f"excuse is {len(excuse)} characters, over the {MAX_EXCUSE_LENGTH} limit"
        )
    if not excuse.endswith("."):
        raise ValueError("excuse must be a single sentence ending with a period")
    return excuse


def write_entry(path: str, excuse: str) -> None:
    """Write the validated excuse to path, without a trailing newline.

    Writes to a temporary file in the same directory and renames it into
    place, so a failed run never leaves a half-written entry behind.
    """
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    tmp_path = os.path.join(directory, ".entry.txt.tmp")
    try:
        with open(tmp_path, "w", encoding="utf-8", newline="") as f:
            f.write(excuse)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
    except OSError:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> int:
    try:
        excuse = validate_excuse(EXCUSE)
        write_entry(OUTPUT_PATH, excuse)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

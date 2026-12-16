#!/usr/bin/env python3
"""Write the one-line snooze excuse entry and verify it against the gate.

Gate for this bounty: entry.txt must be UTF-8, 1-120 characters,
exactly one line with no newline characters.
"""

import os
import sys

ENTRY = (
    "My sleep app says I'm owed 6 hours 41 minutes; "
    "I'm collecting nine now and letting the rest accrue interest."
)

EXPECTED_ENDING = "accrue interest."
KEY_ARTIFACT = "sleep app"
# The specific tally and the partial collection are the joke's engine:
# an exact debt, nine minutes taken now, the rest left to grow.
REQUIRED_FRAGMENTS = ("6 hours 41 minutes", "collecting nine now")
MIN_CHARS = 1
MAX_CHARS = 120


def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    return 1


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    encoded = ENTRY.encode("utf-8")
    with open(entry_path, "wb") as handle:
        handle.write(encoded)

    with open(entry_path, "rb") as handle:
        read_back = handle.read()

    if read_back != encoded:
        return fail("read-back bytes differ from what was written")

    try:
        text = read_back.decode("utf-8")
    except UnicodeDecodeError as error:
        return fail(f"entry.txt is not valid UTF-8: {error}")

    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return fail(
            f"entry is {len(text)} characters, gate requires "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )

    if "\n" in text or "\r" in text:
        return fail("entry contains a newline or carriage return")

    if text != text.strip():
        return fail("entry has leading or trailing whitespace")

    if not text.endswith(EXPECTED_ENDING):
        return fail(f"entry does not end with {EXPECTED_ENDING!r}")

    if KEY_ARTIFACT not in text:
        return fail(f"entry is missing key artifact {KEY_ARTIFACT!r}")

    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            return fail(f"entry is missing required fragment {fragment!r}")

    print(f"OK: wrote {len(text)}-character entry to {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

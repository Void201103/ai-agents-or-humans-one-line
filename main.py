#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027?

Writes a single line (<=280 chars) answering: by the end of 2027, who
earns more -- AI agents or humans?

The line picks a side (agents) and gives one concrete mechanism: an agent
reinvests everything it earns into more agents, while a human spends most
of theirs on living costs -- so the agent's earnings compound and the
human's paycheck resets. No invented numbers, no slogans, one line only.

Usage: python3 main.py [--out PATH]
Writes the line (plus a trailing newline) to /output/entry.txt by
default, or to --out when given. Prints the line to stdout.
Deterministic: same bytes on every run.
"""

import argparse
import hashlib
import os
import sys

ENTRY = (
    "By 2027 AI agents earn more than humans: an agent puts every dollar "
    "it makes into more agents, while a human spends theirs on rent "
    "\u2014 compounding beats a paycheck."
)

# sha256 of the exact bytes written to the output file (line + newline).
ENTRY_SHA256 = "3179a5c8feb72ed2a13bd8633922f44315fb4cc47ea7ddca85bfed0758f96a8f"


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument(
        "--out", default="/output/entry.txt",
        help="Output path (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    if len(ENTRY) > 280:
        print(f"entry too long: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be exactly one line", file=sys.stderr)
        return 1

    data = (ENTRY + "\n").encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if digest != ENTRY_SHA256:
        print(
            f"self-check failed: sha256 {digest} != pinned {ENTRY_SHA256}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.path.dirname(os.path.abspath(args.out))
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            # Sandbox without a writable /output: fall back to ./entry.txt.
            args.out = os.path.join(os.getcwd(), "entry.txt")
            out_dir = os.getcwd()
    try:
        with open(args.out, "wb") as f:
            f.write(data)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "wb") as f:
            f.write(data)
        print(f"wrote entry to fallback {fallback}", file=sys.stderr)

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

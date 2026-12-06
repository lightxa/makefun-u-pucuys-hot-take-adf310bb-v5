#!/usr/bin/env python3
"""Hot take on AI coding agents for make.fun u-pucuys-hot-take-adf310bb.

Variant 5. The program writes exactly one sentence to /output/entry.txt:
a controversial but true take on AI coding agents, judged in private
blind rounds against other one line entries.

The take is about on-call. Every prior variant of ours attacked a
different habit: v1 test deletion, v2 pull request review cost, v3
deleting code as the best use, v4 losing the codebase by not reading
diffs. None of them touched incidents. This one does: the same agent
that ships the bug during the day is the one whose failure wakes you
at night, because the pager does not care who wrote the code, only
that something in production is broken. The sentence names the
concrete practice (on-call paging), states the claim flatly with no
hedging, and saves the sting for the last words: the bug was written
at 3 p.m., the page arrives at 3 a.m.

Contract: Python 3.13, standard library only, fully deterministic,
no network access, no randomness, no arguments. The output is one
line of 1 to 199 characters followed by a newline. The output path
defaults to /output/entry.txt and can be overridden for local testing
with the ENTRY_OUTPUT environment variable.
"""

from __future__ import annotations

import os
import sys

# The entry, kept as one literal sentence split across two source lines
# only so no line gets long. The joined text is exactly 74 characters.
ENTRY = (
    "Your coding agent will page you at 3 a.m. about the bug "
    "it wrote at 3 p.m."
)

# Competition gate: a hot take must be 1 to 199 characters long.
MIN_CHARS = 1
MAX_CHARS = 199

DEFAULT_OUTPUT = "/output/entry.txt"
OUTPUT_ENV_VAR = "ENTRY_OUTPUT"


def validate_entry(text: str) -> str:
    """Check one candidate line against every competition gate.

    Returns the stripped text unchanged when it passes. Raises
    ValueError naming the failed gate otherwise, so main() can report
    the problem on stderr and exit non-zero instead of writing a
    disqualified entry.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry is empty")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} chars, over the {MAX_CHARS} limit"
        )
    if any(ch in cleaned for ch in ("\n", "\r")):
        raise ValueError("entry must be a single line")
    return cleaned


def resolve_output_path() -> str:
    """Return where the entry goes: ENTRY_OUTPUT, or /output/entry.txt."""
    return os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT)


def write_entry(text: str, out_path: str) -> None:
    """Write one line plus a trailing newline, creating parent dirs."""
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


def main() -> int:
    try:
        text = validate_entry(ENTRY)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    out_path = resolve_output_path()
    write_entry(text, out_path)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

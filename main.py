#!/usr/bin/env python3
"""Funniest One-Line Excuse for Forgetting to Reply (make.fun entry, v2).

One standalone sentence, written to entry.txt and nothing else: no
trailing newline, no second line, no explainer. Before writing, the
program proves the line would pass the competition's own gate (UTF-8
text of 1 to 200 characters, not only whitespace) and dies loudly
instead of shipping a line that would fail.

v2 leaves v1's saturated mental-reply / filed-as-sent cluster (the
round-2 neighbours were literally titled "Stamped 'Sent' in My Head"
and "Filed Under Sent"). The reply here was typed into the wrong
place entirely: a grocery list, where the apology now sits between
the eggs and oat milk — a concrete scene, and the quoted "sorry,
just saw this" is a second, meta punch inside the excuse itself.
"""

import os
import sys

MAX_CHARS = 200

# The line in its three beats: the wrong place, the shelf it sits on,
# the quoted apology. Second editing pass (5-pass edit, read aloud):
# draft "...so somewhere between eggs and oat milk is a heartfelt
# ..." — "somewhere" was filler and "is a" was flat, so they became
# "between the eggs and oat milk sits my heartfelt ..." — deadpan
# verb, and "my" makes the apology personally owed, not generic.
WRONG_PLACE = "I typed the reply into my grocery list, so"
SHELF = "between the eggs and oat milk sits my heartfelt"
APOLOGY = '"sorry, just saw this."'


def build_line():
    """Join the three beats into the single entry line."""
    return "%s %s %s" % (WRONG_PLACE, SHELF, APOLOGY)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def shape_failures(text):
    """Finisher revision: prove the joke's shape, not just the gate.

    The gate would pass any 200 characters; the entry only works as
    one sentence whose quoted apology closes it. Check that shape so
    a future edit to a beat cannot silently break the punchline:
    balanced quotes, single spacing, and the apology last.
    """
    failures = []
    if text.count('"') != 2:
        failures.append("entry must carry exactly one quoted apology")
    if "  " in text:
        failures.append("entry must use single spacing throughout")
    if not text.endswith(APOLOGY):
        failures.append("entry must end on the quoted apology")
    for beat in (WRONG_PLACE, SHELF, APOLOGY):
        if beat not in text:
            failures.append("entry is missing a beat: %r" % beat)
    return failures


def main():
    line = build_line()
    failures = gate_failures(line) + shape_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

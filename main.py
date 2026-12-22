#!/usr/bin/env python3
"""Funniest One-Line Excuse for Forgetting to Reply (make.fun entry).

One standalone sentence, written to entry.txt and nothing else: no
trailing newline, no second line, no explainer. Before writing, the
program proves the line would pass the competition's own gate (UTF-8
text of 1 to 200 characters, not only whitespace) and dies loudly
instead of shipping a line that would fail.

The excuse is the reply that only ever existed mentally: answered in
the head, filed as sent by the thumbs, and then the whole department
clocked out. The office metaphor does the work — a mental reply
processed like paperwork by staff who then went home.
"""

import os
import sys

MAX_CHARS = 200

# The line in its three beats: the mental answer, the filing, the
# clock-out. Second editing pass (read aloud): "took the rest of the
# day off" broke the office metaphor the filing beat sets up, so it
# became "clocked out for the day" — same staff, same shift. "That"
# was added after "confidently" because the run-on stumbled aloud.
ANSWER = "I replied in my head so confidently that"
FILING = "my thumbs filed it as sent"
CLOCK_OUT = "and clocked out for the day."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s %s %s" % (ANSWER, FILING, CLOCK_OUT)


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


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

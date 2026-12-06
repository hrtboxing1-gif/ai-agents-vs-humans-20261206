#!/usr/bin/env python3
"""make.fun entry: "AI Agents or Humans: One Line — Who Earns More by 2027?"

The program's whole job is to hand one sentence to the judge. The sentence
lives in entry.txt next to this file; this script reads it, checks it against
the bounty gate (one line, 1 to 280 characters, not blank, no tabs), and
writes the exact same text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). It then reads the output back and refuses to
finish quietly unless the round-trip matches byte for byte.

Standard library only. No network access, no command-line arguments.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHAR_LIMIT = 280


def load_line():
    """Read the recorded line from entry.txt beside this script."""
    recorded = HERE / "entry.txt"
    text = recorded.read_text(encoding="utf-8")
    return text


def gate_problems(text):
    """List every way the line breaks the sealed gate, or nothing."""
    found = []
    if text.strip() == "":
        found.append("line is blank")
    if text != text.strip():
        found.append("line starts or ends with blank space")
    if "\n" in text or "\r" in text:
        found.append("line must be a single line")
    if "\t" in text:
        found.append("line must not contain tab characters")
    if len(text) > CHAR_LIMIT:
        found.append(
            "line is %d characters, over the %d limit" % (len(text), CHAR_LIMIT)
        )
    if len(text) < 1:
        found.append("line is empty")
    return found


def side_problems(text):
    """Check the line actually answers the question, not just fits the gate.

    The bounty is a pick-a-side question (agents or humans), so a line that
    mentions neither side is fence-sitting even if it is one line under the
    limit. And a line that trails off after its em-dash — "Humans win —" and
    nothing after — never lands its reason, so refuse that too.
    """
    found = []
    if "Humans" not in text and "agents" not in text:
        found.append("line must pick a side: name Humans or agents")
    stripped = text.rstrip()
    if stripped.endswith("—") or stripped.endswith("-"):
        found.append("line ends on a dangling dash with no reason after it")
    return found


def main():
    line = load_line()
    problems = gate_problems(line) + side_problems(line)
    if problems:
        for problem in problems:
            print("gate failure: " + problem, file=sys.stderr)
        raise SystemExit(1)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line, encoding="utf-8")

    # Round-trip check: what the judge reads must be exactly what the
    # repository records, so a stray edit in either place fails loudly.
    written_back = out_path.read_text(encoding="utf-8")
    if written_back != line:
        raise SystemExit("round-trip mismatch: output differs from entry.txt")

    print(line)
    print("Wrote %d characters to %s" % (len(line), out_path))


if __name__ == "__main__":
    main()

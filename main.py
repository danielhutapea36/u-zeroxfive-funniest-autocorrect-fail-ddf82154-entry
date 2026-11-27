#!/usr/bin/env python3
"""Funniest Autocorrect Fail — make.fun entry.

Writes one autocorrect fail, a single line, to /output/entry.txt.
Deterministic by design: stdlib only, no network, no randomness,
no clock reads. Two runs produce byte-identical output.

The fail: the sender emailed a judge "yes, your honour", and
autocorrect sent "yes, your horror" instead. The joke is the
one-word slip in the most formal setting imaginable — addressing
a judge — where a single wrong word turns respect into an insult.
The humour lands in the second half, "and now I'm in contempt",
where the consequence fits the crime: insulting a judge in
writing is exactly what contempt of court is for.
"""

import os

# The fail is a single constant so the line stays visible in the
# code: the joke is the line itself, and nothing is assembled
# around it.
_LINE = "I emailed the judge 'yes, your honour' \u2014 autocorrect sent 'yes, your horror', and now I'm in contempt."

MAX_LINE_CHARS = 199  # competition gate: 1 to 199 characters


def build_line() -> str:
    """Return the one autocorrect fail to enter.

    The result must be exactly one line of 1 to 199 characters:
    a stray newline in it would silently break the entry format,
    so fail loudly instead of writing a malformed file. It must
    also be more than white space: the gate refuses a file that
    is only white space. Control characters are refused too: one
    could break how the judge displays the line.
    """
    line = _LINE
    if not line.strip():
        raise ValueError("line must not be only white space")
    if line != line.strip():
        raise ValueError("line must not start or end with white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "  " in line:
        raise ValueError("line must not contain a double space")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")
    return line


def resolve_output_path() -> str:
    """Return the path of the file the fail is written to.

    The kit sets MAKEFUN_OUTPUT_DIR for the run; when it is absent
    we fall back to the conventional ``/output`` directory so the
    program still behaves the same way when run by hand.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    """Write the fail to the output file, with no trailing newline.

    The gate requires 1 to 199 characters of UTF-8 text, so the
    fail is validated here before it is written: one line, no
    leading or trailing white space, and within the limit. After
    writing, the file is read back and its character count
    re-checked, so a truncated or altered write fails loudly
    instead of shipping a bad entry.
    """
    line = build_line()
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        raise ValueError("line must be 1 to 199 characters")
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("written line does not match the built line")
    if not 1 <= len(written) <= MAX_LINE_CHARS:
        raise ValueError("written line is outside 1 to 199 characters")


if __name__ == "__main__":
    main()

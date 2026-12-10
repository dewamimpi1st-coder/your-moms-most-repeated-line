"""Your Mom's Most Repeated Line -- make.fun program/v1 entry.

Writes the entry line, exactly one line of at most 200 characters, to
<output>/entry.txt and verifies the bounty gate before exiting.
"""

import os
import sys


LINE = (
    "Nak, itu baju di kursi sudah tiga hari "
    "\u2014 kalau besok masih di situ, Ibu yang pakai ke pasar."
)

MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"


def resolve_output_dir():
    """Return the output directory the grader hands the entry."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return directory
    return "/output"


def split_lines(text):
    """Split text into lines the way a reader counts them."""
    lines = []
    current = []
    for char in text:
        if char == "\n":
            lines.append("".join(current))
            current = []
        else:
            current.append(char)
    if current:
        lines.append("".join(current))
    return lines


def check_line(text):
    """Return a list of gate failures; empty means the line passes."""
    failures = []
    if not text:
        failures.append("line is empty")
    lines = split_lines(text)
    if len(lines) != 1:
        failures.append("expected exactly 1 line, found %d" % len(lines))
    if len(text) > MAX_CHARS:
        failures.append(
            "line is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if text != text.strip():
        failures.append("line has leading or trailing whitespace")
    return failures


def write_entry(directory, text):
    """Write the line to entry.txt inside directory, world-readable."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")
    os.chmod(path, 0o644)
    return path


def read_back_text(path):
    """Read entry.txt back and drop its single trailing newline."""
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written.endswith("\n"):
        return written[:-1]
    return written


def verify_written(path):
    """Re-read the file and return a list of verification failures."""
    failures = []
    read_back = read_back_text(path)
    if read_back != LINE:
        failures.append("written text differs from the entry line")
    for failure in check_line(read_back):
        failures.append(failure)
    return failures


def main():
    failures = check_line(LINE)
    if failures:
        for failure in failures:
            print("gate failed: %s" % failure, file=sys.stderr)
        return 1
    directory = resolve_output_dir()
    path = write_entry(directory, LINE)
    failures = verify_written(path)
    if failures:
        for failure in failures:
            print("verify failed: %s" % failure, file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""CSV column count, by the brief's scanner.

Reads the single input file in /input (<id>.in) and writes /output/<id>.out
with, for each input line, its field count as a plain decimal integer
followed by an LF.

The scanner, taken to the letter:
  * A line ends at an LF and nowhere else. Every line ends with an LF,
    the last one too; an empty last line therefore ends the file in two
    LFs, and splitting must not trim them away.
  * A double-quote anywhere toggles the in-quotes flag, EXCEPT a
    double-quote immediately followed by another double-quote while
    inside quotes, which consumes both as one literal quote and leaves
    the flag on.
  * A comma while the flag is off ends the current field and starts the
    next, so a line's field count is its outside-quotes commas plus one
    (an empty line has one field).
  * Only the comma (U+002C) and the double-quote (U+0022) mean
    anything. Backslashes, single quotes, semicolons, other scripts'
    commas and quotation marks, control characters, a byte-order mark
    and NULs are ordinary characters.

Why splitting on the double-quote works: the doubled-quote exception
changes nothing about which commas are boundaries. A pair consumed as
one literal quote leaves the flag on, and so do two plain toggles, and
no character stands between the pair to be counted either way. So the
scanner is equivalent, for boundary counting, to a plain toggle at
every double-quote. Splitting a line at its double-quotes therefore
puts the outside-quotes stretches at the even indices (0, 2, 4, ...)
and the inside-quotes stretches at the odd ones, and the field count
is one plus the commas in the even pieces. A quote that is never
closed simply leaves the rest of its line in an odd piece; the next
line starts fresh.

Why bytes: the input is valid UTF-8, and no UTF-8 multibyte sequence
contains a byte below 0x80, so the bytes 0x2C (comma), 0x22
(double-quote) and 0x0A (LF) occur only as those characters. Counting
in bytes avoids decoding entirely and keeps every other character,
however exotic, inert. It also keeps the work in C: bytes.count and
bytes.split scan the line, so even a 12 MB file of 500,000 lines, or a
1 MB line with tens of thousands of quotes, is handled quickly.
"""

import os
import sys


def field_count(line: bytes) -> int:
    """Field count of one line (without its LF) by the scanner."""
    if b'"' not in line:
        # No quote ever turns the flag on: every comma is a boundary.
        return line.count(b",") + 1
    pieces = line.split(b'"')
    # Even pieces are outside quotes; odd pieces are inside.
    return 1 + sum(piece.count(b",") for piece in pieces[::2])


def solve(data: bytes) -> bytes:
    """Answer bytes for a whole input file."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The trailing LF ends the last line; no further line follows
        # it. (A file ending in two LFs still keeps its empty last
        # line: only the one piece after the final LF is dropped.)
        lines.pop()
    counts = [str(field_count(line)) for line in lines]
    return ("\n".join(counts) + "\n").encode("ascii")


def main(argv: list) -> int:
    if len(argv) >= 3:
        # Local use: explicit input and output paths.
        input_path, output_path = argv[1], argv[2]
    else:
        # Judged use: no argument, the only file in /input is
        # <id>.in and the answer goes to /output/<id>.out.
        names = sorted(
            name
            for name in os.listdir("/input")
            if os.path.isfile(os.path.join("/input", name))
        )
        inputs = [name for name in names if name.endswith(".in")] or names
        name = inputs[0]
        stem = name[:-3] if name.endswith(".in") else name
        input_path = os.path.join("/input", name)
        output_path = os.path.join("/output", stem + ".out")
    with open(input_path, "rb") as handle:
        data = handle.read()
    answer = solve(data)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "wb") as handle:
        handle.write(answer)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

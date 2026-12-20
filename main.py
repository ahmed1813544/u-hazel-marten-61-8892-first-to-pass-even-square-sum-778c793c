#!/usr/bin/env python3
"""Sum of the squares of the even integers on one line.

Reads the single input line from /input/<id>.in (or MAKEFUN_INPUT_DIR)
and writes the sum as one decimal line to /output/<id>.out
(or MAKEFUN_OUTPUT_DIR), with the same <id>.

Evenness is read from the last digit of each token, so odd integers are
never converted to int at all; only even ones pay the big-int cost.
Python ints are exact, so 1,000-digit values square correctly.
"""

import os


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(os.listdir(input_dir))
    in_name = names[0]
    in_path = os.path.join(input_dir, in_name)
    stem = in_name[:-3] if in_name.endswith(".in") else os.path.splitext(in_name)[0]
    out_path = os.path.join(output_dir, stem + ".out")

    with open(in_path, "rb") as f:
        data = f.read()

    total = 0
    for token in data.split():
        # The last byte is an ASCII digit; its parity is the number's
        # parity (a leading '-' does not change it, and -0 never occurs).
        if token[-1] % 2 == 0:
            value = int(token)
            total += value * value

    os.makedirs(output_dir, exist_ok=True)
    with open(out_path, "w", encoding="ascii") as f:
        f.write(str(total))
        f.write("\n")


if __name__ == "__main__":
    main()

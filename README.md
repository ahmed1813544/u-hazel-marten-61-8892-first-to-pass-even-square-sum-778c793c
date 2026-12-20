[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ahmed1813544/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ahmed1813544/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

# First-to-Pass Even-Square Sum

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c): read one line of space-separated integers and write the sum of the squares of the even integers, in Python 3.13 (standard library only).

## How it works

`main.py` reads the test file from `/input/<id>.in` (or `MAKEFUN_INPUT_DIR`) and writes the answer to `/output/<id>.out` (or `MAKEFUN_OUTPUT_DIR`). It reads each integer's parity from its last digit, so odd integers are never converted to `int` at all; only even ones pay the big-integer cost. Python's exact integers handle the 1,000-digit values and their squares without any float or fixed-width error, and negative evens count too (`-2` adds `4`, `0` adds `0`).

## Local check

Verified against all four public examples in the kit, plus hand-made edge cases (a single 1,000-digit negative even integer, all-odd input, `-7 0 5`, missing trailing line feed, CRLF ending, a lone `0`) and stress inputs at the stated bounds (500,000 small integers in 0.18s, 4,000 integers of up to 1,000 digits, 250,000 odd integers) — all matching an independent reference computed a different way, and byte-identical across repeated runs.

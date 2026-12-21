# First-to-Pass Even-Square Sum

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ENZO-JIE/makefun-even-square-sum/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ENZO-JIE/makefun-even-square-sum/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty [First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

A Python 3.13 program that reads integers from standard input and prints
the sum of the squares of the even integers.

- Input: whitespace-separated integers, on one line or across multiple
  lines. Negative numbers and `0` are allowed. Odd integers are ignored.
- Output: a single decimal integer — the sum of squares of the even
  input values. Empty input outputs `0`.

## Usage

```bash
python3 solve.py
```

Then type or pipe the integers in, for example:

```bash
echo "1 2 3 4" | python3 solve.py
# 20
```

because `2^2 + 4^2 = 4 + 16 = 20`.

More examples:

```bash
printf -- "-2 -3 0 5\n6\n" | python3 solve.py
# 40

printf "" | python3 solve.py
# 0
```

## Implementation

`solve.py` reads all of stdin at once with
`sys.stdin.buffer.read().split()`, converts each token with `int()`,
keeps the even values (`n & 1 == 0`, which also handles negative
numbers correctly), and accumulates `n * n`. This handles inputs of
hundreds of thousands of integers comfortably within typical time and
memory limits.

## License

MIT — see [LICENSE](LICENSE).

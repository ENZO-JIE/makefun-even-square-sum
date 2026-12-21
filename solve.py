#!/usr/bin/env python3
"""First-to-Pass Even-Square Sum.

Read integers from stdin (whitespace-separated, possibly across multiple
lines) and print the sum of the squares of the even integers.
Odd integers are ignored. Negative numbers and 0 are allowed.
Empty input prints 0.
"""

import sys


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    total = 0
    for token in data:
        n = int(token)
        if n & 1 == 0:
            total += n * n
    sys.stdout.write(str(total) + "\n")


if __name__ == "__main__":
    solve()

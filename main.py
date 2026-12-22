#!/usr/bin/env python3
"""Sum the squares of the even integers in one line of stdin.

Reads all of standard input (the brief promises one line of
space-separated integers, possibly hundreds of thousands of them),
ignores odd integers, and prints the sum of squares of the even
ones as a single decimal number. Negative evens count too:
(-4) is even and squares to 16. Empty input prints 0.
"""
import sys


def main() -> None:
    data = sys.stdin.buffer.read().split()
    total = 0
    for tok in data:
        n = int(tok)
        if n % 2 == 0:
            total += n * n
    sys.stdout.write(str(total) + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Approximate pi with the Leibniz formula.

    pi / 4 = 1 - 1/3 + 1/5 - 1/7 + ...  =  sum_{k=0}^{inf} (-1)^k / (2k + 1)

Usage:
    python leibniz_pi.py          # asks for n
    python leibniz_pi.py 1000000  # n given as argument
"""

import math
import sys


def leibniz_pi(n: int) -> float:
    """Return the approximation of pi using the first n terms of the Leibniz series."""
    if n < 1:
        raise ValueError("n must be a positive integer")

    total = 0.0
    sign = 1.0
    for k in range(n):
        total += sign / (2 * k + 1)
        sign = -sign
    return 4 * total


def main() -> None:
    if len(sys.argv) > 1:
        raw = sys.argv[1]
    else:
        raw = input("Number of terms n: ")

    try:
        n = int(raw)
        approx = leibniz_pi(n)
    except ValueError as err:
        print(f"Invalid input: {err}")
        sys.exit(1)

    print(f"n         = {n}")
    print(f"Leibniz   = {approx:.12f}")
    print(f"math.pi   = {math.pi:.12f}")
    print(f"Abs error = {abs(approx - math.pi):.3e}")


if __name__ == "__main__":
    main()

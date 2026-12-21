#!/usr/bin/env python3
"""First-to-Pass Even-Square Sum.

Reads the one line of space-separated integers in /input/<id>.in
and writes the sum of the squares of the even integers to
/output/<id>.out. Odd integers are ignored; 0 and negative even
integers count (0 adds 0, -2 adds 4).

Hand-written 2026-12-21. Inputs can hold 500,000 integers of up
to 1,000 digits each, so parity is decided from the token's last
byte before any int() conversion: odd tokens, however huge, are
never converted at all. Even tokens convert exactly (Python int)
and square exactly; the answer stays within the default
int-to-text digit limit. Revised once by hand: parity from the
last byte, so odd thousand-digit tokens are never converted.
"""
import os


def solve(data):
    total = 0
    for token in data.split():
        if token[-1] in b"02468":
            value = int(token)
            total += value * value
    return str(total).encode() + b"\n"


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    os.makedirs("/output", exist_ok=True)
    for name in names:
        with open("/input/" + name, "rb") as handle:
            result = solve(handle.read())
        with open("/output/" + name[:-3] + ".out", "wb") as handle:
            handle.write(result)


if __name__ == "__main__":
    main()

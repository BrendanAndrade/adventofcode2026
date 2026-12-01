#!/usr/bin/env python3
import argparse
from functools import reduce
from itertools import count, product
import sys
from pathlib import Path


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Advent of Code 2026 - Day 1")
    parser.add_argument("filename", type=Path, help="path to the input file")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)

    try:
        text = args.filename.read_text()
    except OSError as e:
        print(f"error: cannot read {args.filename}: {e}", file=sys.stderr)
        return 1

    data = text.splitlines()

    solution = {}
    for x in data:
        solution[x] = solution.get(x, 0) + 1

    sorted_solution = sorted(solution.items(), key=lambda x: x[1], reverse=True)

    answer = 1;
    for line, _ in sorted_solution[:3]:
        answer *= int(line)
    print(answer)
    return 0


if __name__ == "__main__":
    sys.exit(main())

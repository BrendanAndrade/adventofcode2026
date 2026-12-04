#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Advent of Code 2026 - Day 3")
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
    data = [list(line) for line in text.splitlines()]

    count = 0

    for row_idx, row in enumerate(data):
        for col_idx, col in enumerate(row):
            if col == '#':
                for i,cell in enumerate(data[row_idx][col_idx+1:],start=1):
                    if cell == '#':
                        if row_idx + i >= len(data):
                            break
                        if data[row_idx+i][col_idx] == '#' and data[row_idx+i][col_idx+i] == '#':
                            count += 1
    print(f"Part 1: {count}")

    trees = {(r, c) for r, row in enumerate(data) for c, item in enumerate(row) if item == '#'}
    count2 = 0
    for r in range(len(data)):
        for c in range(len(data[0])):
            if (r, c) in trees:
                for i in range(r, len(data)):
                    for j in range(c+1, len(data[0])):
                        if (i,j) in trees and (i+j-c,j+r-i) in trees and (r+j-c,c+r-i) in trees:
                            count2 += 1
    print(f"Part 2: {count2}")

                        


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Advent of Code 2026 - Day 4")
    parser.add_argument("filename", type=Path, help="path to the input file")
    return parser.parse_args(argv)

def calculate_instructions(line):
    unique_chars = len(set(line)-set("?"))
    if unique_chars == 0:
        return 1
    for i in range(unique_chars,len(line)+1):
        lead_blanks = len(line) - len(line.lstrip('?'))
        ring = [None] * i
        correct = True
        for j in range(lead_blanks, len(line)):
            if ring[j % i] != line[j] and line[j] != "?" and ring[j % i]:
                correct = False
                break
            elif line[j] != "?":
                ring[j % i] = line[j]
        if correct:
            return i
            

def main(argv=None):
    args = parse_args(argv)

    try:
        text = args.filename.read_text()
    except OSError as e:
        print(f"error: cannot read {args.filename}: {e}", file=sys.stderr)
        return 1

    data = text.splitlines()

    instructions = 0

    for line in data:
        instructions += calculate_instructions(line)
                    
    print(f"Part 1 Instructions: {instructions}")

    p2data = "".join(data)
    p2instructions = calculate_instructions(p2data)
    print(f"Part 2 Instructions: {p2instructions}")

    return 0


if __name__ == "__main__":
    sys.exit(main())

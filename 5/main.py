#!/usr/bin/env python3
import argparse
from math import floor
import sys
from pathlib import Path


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Advent of Code 2026 - Day 5")
    parser.add_argument("filename", type=Path, help="path to the input file")
    return parser.parse_args(argv)

def do_command(input,cmd):
    cmd = str(cmd).strip("[]")
    if cmd.isdecimal():
        if input == "0":
            return cmd
        else:
            return input + cmd
    elif cmd.startswith("*"):
        return str(int(input) * int(cmd[1:]))
    elif cmd.startswith("/"):
        return str(floor(float(input) / float(cmd[1:])))
    elif "->" in cmd:
        [a,b] = cmd.split("->")[:2]
        return input.replace(a,b)
    elif cmd == "oct":
        return str(oct(int(input))[2:])
    elif cmd == "bksp":
        if len(input) == 0 or len(input) == 1:
            return "0"
        else:
            return input[:-1]
    elif cmd == "nopress":
        return input
    else:
        raise ValueError(f"Unknown command: {cmd}")


def main(argv=None):
    args = parse_args(argv)

    try:
        text = args.filename.read_text()
    except OSError as e:
        print(f"error: cannot read {args.filename}: {e}", file=sys.stderr)
        return 1

    raw_data = text.split()

    data = raw_data.copy()
    data.extend(["nopress","nopress"])

    ans = set()
    for cmd1 in data:
        for cmd2 in data:
            for cmd3 in data:
                input = "0"
                input = do_command(input,cmd1)
                input = do_command(input,cmd2)
                input = do_command(input,cmd3)
                ans.add(input)

    print(f"Part 1: {sum(int(x) for x in ans)}")

    visited = set([0])
    new = set([0])
    while new:
        next = new.pop()
        for cmd in data:
            screen = do_command(str(next),cmd)
            if int(screen) < 10000:
                if int(screen) not in visited:
                    visited.add(int(screen))
                    new.add(int(screen))

    print(f"Part 2: {sum(int(x) for x in visited)}")
            

        


    return 0


if __name__ == "__main__":
    sys.exit(main())

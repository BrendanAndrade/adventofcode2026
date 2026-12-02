#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Advent of Code 2026 - Day 1")
    parser.add_argument("filename", type=Path, help="path to the input file")
    return parser.parse_args(argv)

def calculate_distance(map, data):
    distance = 0
    current_location = 'r'

    for char in data:
        start = map.index(current_location)
        distance += map[start+1:].index(char) + 1
        current_location = char

    return distance

def main(argv=None):
    args = parse_args(argv)

    try:
        text = args.filename.read_text()
    except OSError as e:
        print(f"error: cannot read {args.filename}: {e}", file=sys.stderr)
        return 1

    data = list(text.strip())  
    map = ['r','o','y','g','b','v','r','o','y','g','b','v']

    print("Part 1:", calculate_distance(map,data))

    sort_color = 'r'
    sorted_data = []
    while data:
        sorted_data.extend([sort_color]*data.count(sort_color))
        data = [x for x in data if x != sort_color]
        for i in range(5, 0, -1): 
            new_sort_color = map[map.index(sort_color)+i]
            if new_sort_color in data:
                sort_color = new_sort_color
                break

    print("Part 2:", calculate_distance(map,sorted_data))

        
    return 0


if __name__ == "__main__":
    sys.exit(main())

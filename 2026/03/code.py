# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic
#
# https://adventofcode.com/2026/day/3

def read_file(filename: str = "input.txt") -> list:
    with open(f"{__file__.rstrip('code.py')}{filename}", "r") as f:
        return [[1 if x == "#" else 0 for x in line.strip() ] for line in f.readlines()]

def part1(vals: list) -> int:
    len_x: int = len(vals[0])
    len_y: int = len(vals)
    min_len: int = min(len_x, len_y)
    counter: int = 0
    for y in range(len_y - 1):
        for x in range(len_x - 1):
            for i in range(1, min_len - max(x, y)):
                if all([vals[y][x], vals[y+i][x], vals[y][x+i], vals[y+i][x+i]]):
                    counter += 1
    return counter

def part2(vals: list) -> int:
    pass

if __name__ == "__main__":
    vals: list = read_file()
    print(f"Part 1: {part1(vals)}")
    print(f"Part 2: {part2(vals)}")

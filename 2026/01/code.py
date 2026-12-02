# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic
#
# https://adventofcode.com/2026/day/1

def read_file(filename: str = "input.txt") -> list:
    with open(f"{__file__.rstrip('code.py')}{filename}", "r") as f:
        return [int(line.strip()) for line in f.readlines()]

def count_and_sort(vals: list) -> list:
    count: dict = {}
    for val in vals:
        count[val] = count.get(val, 0) + 1
    return [k for k, _ in sorted(count.items(), key=lambda item: item[1], reverse=True)]

def part1(vals: list) -> int:
    result: list = vals[:3]
    return result[0] * result[1] * result[2]

def part2(vals: list) -> int:
    result: list = vals[-3:]
    return result[0] * result[1] * result[2]

if __name__ == "__main__":
    vals: list = read_file()
    sorted_vals: list = count_and_sort(vals)
    print(f"Part 1: {part1(sorted_vals)}")
    print(f"Part 2: {part2(sorted_vals)}")

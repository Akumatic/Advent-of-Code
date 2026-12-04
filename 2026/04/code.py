# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic
#
# https://adventofcode.com/2026/day/4

def read_file(filename: str = "input.txt") -> list:
    with open(f"{__file__.rstrip('code.py')}{filename}", "r") as f:
        return [line.strip() for line in f.readlines()]

def check_validity(barcode, pattern) -> bool:
    len_pattern: int = len(pattern)
    pattern_l: list[str] = list(pattern)
    for i in range(len(barcode)):
        if barcode[i] == '?':
            continue
        idx = i % len_pattern
        if pattern_l[idx] == '?':
            pattern_l[idx] = barcode[i]
        elif pattern_l[idx] != barcode[i]:
            return False
    return True

def find_pattern_length(barcode) -> int:
    for i in range(1, len(barcode) + 1):
        if check_validity(barcode, barcode[:i]):
            return i
    return 0

def part1(vals: list) -> int:
    return sum(find_pattern_length(barcode) for barcode in vals)

def part2(vals: list) -> int:
    return find_pattern_length("".join(vals))

if __name__ == "__main__":
    vals: list = read_file()
    print(f"Part 1: {part1(vals)}")
    print(f"Part 2: {part2(vals)}")

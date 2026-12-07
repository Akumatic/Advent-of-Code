# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic

from code import read_file, assemble_grid, part1, part2

def test():
    mapping: list[str] = read_file("test_input.txt")
    grid: list[list[int]] = assemble_grid(mapping)
    assert part1(grid) == 6
    print("Passed Part 1")

if __name__ == "__main__":
    test()

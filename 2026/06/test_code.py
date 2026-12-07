# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic

from code import read_file, assemble_grid, part1, part2

def test():
    mapping: list[str] = read_file("test_input.txt")
    grid: list[list[int]] = assemble_grid(mapping)
    assert part1(grid) == 6
    print("Passed Part 1")
    assert part2(grid, 7, ((1,11,20), (2,10,22), (3,12,20))) == "12,22"
    print("Passed Part 2")

if __name__ == "__main__":
    test()

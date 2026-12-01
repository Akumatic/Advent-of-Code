# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic

from code import read_file, count_and_sort, part1, part2

def test():
    vals = read_file("test_input.txt")
    sorted_vals = count_and_sort(vals)
    assert part1(sorted_vals) == 186276
    print("Passed Part 1")
    assert part2(sorted_vals) == 193050
    print("Passed Part 2")

if __name__ == "__main__":
    test()

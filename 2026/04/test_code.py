# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic

from code import read_file, find_pattern_length, part1, part2

def test():
    tests = [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
    ]
    for barcode, solution in tests:
        assert find_pattern_length(barcode) == solution
    assert part1([barcode for barcode, _ in tests]) == 16
    print("Passed Part 1")
    assert part2(read_file("test_input.txt"))
    print("Passed Part 2")

if __name__ == "__main__":
    test()

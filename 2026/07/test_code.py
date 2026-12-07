# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic

from code import read_file, part1

def test():
    instructions: dict = read_file("test_input.txt")
    assert part1(instructions) == '10185,13797'
    print("Passed Part 1")

if __name__ == "__main__":
    test()

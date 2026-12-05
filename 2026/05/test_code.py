# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic

from code import read_file, exec_instruction, part1, part2

def test():
    assert exec_instruction(0, '3') == 3
    assert exec_instruction(3, '3') == 33
    assert exec_instruction(0, '*11') == 0
    assert exec_instruction(123, '*11') == 1353
    assert exec_instruction(118, '/7') == 16
    assert exec_instruction(16, '/7') == 2
    assert exec_instruction(101, '1->8') == 808
    assert exec_instruction(0, '0->8') == 8
    assert exec_instruction(123, 'oct') == 173
    assert exec_instruction(173, 'oct') == 255
    assert exec_instruction(26, 'bksp') == 2
    assert exec_instruction(2, 'bksp') == 0
    assert exec_instruction(0, 'bksp') == 0
    print("Passed instruction tests")
    instructions = read_file("test_input.txt")
    assert part1(instructions) == 4268
    print("Passed Part 1")
    assert part2(instructions) == 35332647
    print("Passed Part 2")

if __name__ == "__main__":
    test()

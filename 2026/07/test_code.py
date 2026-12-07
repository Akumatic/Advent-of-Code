# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic

from code import read_file, solve_linear_equations

def test():
    instructions: tuple[tuple[str, dict]] = read_file("test_input.txt")
    assert solve_linear_equations(instructions, 'SHOVEL') == (10185, 13797)
    print("Passed Test")

if __name__ == "__main__":
    test()

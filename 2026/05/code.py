# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic
#
# https://adventofcode.com/2026/day/5

import re

def read_file(filename: str = "input.txt") -> list:
    with open(f"{__file__.rstrip('code.py')}{filename}", "r") as f:
        return re.findall(r'\[(.*?)\]', f.readline().strip())

def exec_instruction(value: int, instruction: str, limit: bool = False) -> int:
    result: int
    match instruction:
        case 'bksp':
            value_str: str = str(value)
            result = 0 if len(value_str) < 2 else int(value_str[:-1])
        case 'oct':
            result = int(oct(value)[2:])
        case instruction if '->' in instruction:
            old, new = instruction.split('->')
            result = int(str(value).replace(old, new))
        case instruction if instruction.startswith('*'):
            result = value * int(instruction[1:])
        case instruction if instruction.startswith('/'):
            result = value // int(instruction[1:])
        case _:
            result = int(instruction) if value == 0 else value * 10 + int(instruction)
    return value if limit and len(str(result)) > 4 else result

def iterate(instructions: list, values: set[int] = {0}, limit: bool = False) -> set:
    result: set[int] = set()
    for value in values:
        result.add(value)
        for instruction in instructions:
            result.add(exec_instruction(value, instruction, limit))
    return result

def part1(instructions: list) -> int:
    result: set[int] = {0}
    for _ in range(3):
        result = iterate(instructions, result)
    return sum(result)

def part2(instructions: list) -> int:
    result: set[int] = {0}
    while True:
        new_result = iterate(instructions, result, True)
        if result == new_result:
            return sum(result)
        result = new_result

if __name__ == "__main__":
    instructions: list[str] = read_file()
    print(f"Part 1: {part1(instructions)}")
    print(f"Part 2: {part2(instructions)}")

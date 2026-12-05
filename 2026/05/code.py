# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic
#
# https://adventofcode.com/2026/day/5

import re

def read_file(filename: str = "input.txt") -> list:
    with open(f"{__file__.rstrip('code.py')}{filename}", "r") as f:
        return re.findall(r'\[(.*?)\]', f.readline().strip())

def exec_instruction(value: int, instruction: str) -> int:
    match instruction:
        case 'bksp':
            value_str: str = str(value)
            return 0 if len(value_str) < 2 else int(value_str[:-1])
        case 'oct':
            return int(oct(value)[2:])
        case instruction if '->' in instruction:
            old, new = instruction.split('->')
            return int(str(value).replace(old, new))
        case instruction if instruction.startswith('*'):
            return value * int(instruction[1:])
        case instruction if instruction.startswith('/'):
            return value // int(instruction[1:])
        case _:
            return int(instruction) if value == 0 else value * 10 + int(instruction)

def iterate(instructions: list, values: set[int] = {0}) -> set:
    result: set[int] = set()
    for value in values:
        result.add(value)
        for instruction in instructions:
            result.add(exec_instruction(value, instruction))
    return result

def part1(instructions: list) -> int:
    result: set[int] = {0}
    for _ in range(3):
        result = iterate(instructions, result)
    return sum(result)

def part2(instructions: list) -> int:
    pass

if __name__ == "__main__":
    instructions: list[str] = read_file()
    print(f"Part 1: {part1(instructions)}")
    print(f"Part 2: {part2(instructions)}")

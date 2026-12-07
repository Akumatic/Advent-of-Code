# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic
#
# https://adventofcode.com/2026/day/7

import re
from enum import Enum

class InstructionType(Enum):
    ABSOLUTE = 1
    RELATIVE = 2
    BETWEEN = 3

def read_file(filename: str = "input.txt") -> dict:
    with open(f"{__file__.rstrip('code.py')}{filename}", "r") as f:
        return dict(parse_instruction(line.strip()) for line in f.readlines())

def parse_instruction(instruction: str) -> tuple[str, dict]:
    if "is at" in instruction:
        r = re.search(r"(\S+) is at (-?\d+),(-?\d+)", instruction)
        if r:
            return r.group(1), {
                    'type': InstructionType.ABSOLUTE,
                    'x': int(r.group(2)),
                    'y': int(r.group(3)),
                }
    elif "from" in instruction:
        r = re.search(r"(\S+) is ([+-]?\d+),([+-]?\d+) from (\S+)", instruction)
        if r:
            return r.group(1), {
                    'type': InstructionType.RELATIVE,
                    'dx': int(r.group(2)),
                    'dy': int(r.group(3)),
                    'p': r.group(4),
                }
    elif "is between" in instruction:
        r = re.search(r"(\S+) is between (\S+) and (\S+)", instruction)
        if r:
            return r.group(1), {
                    'type': InstructionType.BETWEEN,
                    'p': r.group(2),
                    'q': r.group(3),
                }
    return None

def get_location(key: str, instructions: dict, cache: dict) -> tuple[int, int]:
    if key in cache:
        return cache[key]

    match instructions[key]['type']:
        case InstructionType.ABSOLUTE:
            location = (instructions[key]['x'], instructions[key]['y'])
        case InstructionType.RELATIVE:
            px, py = get_location(instructions[key]['p'], instructions, cache)
            location = (px + instructions[key]['dx'], py + instructions[key]['dy'])
        case InstructionType.BETWEEN:
            px, py = get_location(instructions[key]['p'], instructions, cache)
            qx, qy = get_location(instructions[key]['q'], instructions, cache)
            location = (px + qx) // 2, (py + qy) // 2

    cache[key] = location
    return location

def part1(instructions: dict, locations: dict = dict()) -> str:
    x, y = get_location('SHOVEL', instructions, locations)
    return f"{x},{y}"

def part2(instructions: dict) -> str:
    pass

if __name__ == "__main__":
    instructions: dict = read_file()
    print(f"Part 1: {part1(instructions)}")
    print(f"Part 2: {part2(instructions)}")

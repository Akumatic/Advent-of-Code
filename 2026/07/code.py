# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic
#
# https://adventofcode.com/2026/day/7

import re, z3
from enum import Enum

class InstructionType(Enum):
    ABSOLUTE = 1
    RELATIVE = 2
    BETWEEN = 3

def read_file(filename: str = "input.txt") -> tuple[tuple[str, dict]]:
    with open(f"{__file__.rstrip('code.py')}{filename}", "r") as f:
        return tuple(parse_instruction(line.strip()) for line in f.readlines())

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

def get_solver_location(key: str, locations: dict) -> tuple[z3.ArithRef, z3.ArithRef]:
    if key not in locations:
        locations[key] = (z3.Real(f"{key}_x"), z3.Real(f"{key}_y"))
    return locations[key]

def solve_linear_equations(instructions: tuple, target: str) -> tuple[z3.RatNumRef, z3.RatNumRef]:
    solver = z3.Solver()
    locations = dict()
    for key, instruction in instructions:
        lx, ly = get_solver_location(key, locations)
        match instruction['type']:
            case InstructionType.ABSOLUTE:
                solver.add(lx == instruction['x'])
                solver.add(ly == instruction['y'])
            case InstructionType.RELATIVE:
                px, py = get_solver_location(instruction['p'], locations)
                solver.add(lx == px + instruction['dx'])
                solver.add(ly == py + instruction['dy'])
            case InstructionType.BETWEEN:
                px, py = get_solver_location(instruction['p'], locations)
                qx, qy = get_solver_location(instruction['q'], locations)
                solver.add(2 * lx == px + qx)
                solver.add(2 * ly == py + qy)

    if solver.check() == z3.sat:
        model = solver.model()
        tx, ty = get_solver_location(target, locations)
        return model.eval(tx), model.eval(ty)

def part1(instructions: tuple[tuple[str, dict]]) -> str:
    x, y = solve_linear_equations(instructions, 'SHOVEL')
    return f"{x},{y}"

def part2(instructions: tuple[tuple[str, dict]]) -> str:
    x, y = solve_linear_equations(instructions, 'X')
    return f"{x},{y}"

if __name__ == "__main__":
    instructions: tuple[tuple[str, dict]] = read_file()
    print(f"Part 1: {part1(instructions)}")
    print(f"Part 2: {part2(instructions)}")

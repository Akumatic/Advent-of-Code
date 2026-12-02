# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic
#
# https://adventofcode.com/2026/day/2

def read_file(filename: str = "input.txt") -> str:
    with open(f"{__file__.rstrip('code.py')}{filename}", "r") as f:
        return [line.strip() for line in f.readlines()][0]

def walk(instructions: str, pattern: str = 'roygbv', start: str = 'r') -> int:
    pattern_len: int = len(pattern)
    ins_len: int =  len(instructions)
    cur_waypoint: int = pattern.index(start)
    steps: int = 0
    cur_ins: int = 0
    next_waypoint: int

    while cur_ins < ins_len:
        next_waypoint = (cur_waypoint + 1) % pattern_len
        steps += 1
        if instructions[cur_ins] == pattern[next_waypoint]:
            cur_ins += 1
        cur_waypoint = next_waypoint
    return steps

def rearrange(instructions: str, pattern: str = 'roygbv', start: str = 'r') -> str:
    pattern_len: int = len(pattern)
    cur_waypoint: int = pattern.index(start)
    rearrangement: list = []
    occurances: dict = {}
    next_pattern_idx: int
    next_waypoint: str

    for ins in instructions:
        occurances[ins] = occurances.get(ins, 0) + 1

    while occurances:
        for i in range(pattern_len, 0, -1):
            next_pattern_idx = (cur_waypoint + i) % 6
            next_waypoint = pattern[next_pattern_idx]
            if next_waypoint in occurances:
                rearrangement.append(next_waypoint)
                occurances[next_waypoint] -= 1
                if occurances[next_waypoint] == 0:
                    del occurances[next_waypoint]
                cur_waypoint = next_pattern_idx
                break

    return "".join(rearrangement)

def part1(vals: str) -> int:
    return walk(vals)

def part2(vals: str) -> int:
    return walk(rearrange(vals))

if __name__ == "__main__":
    vals: str = read_file()
    print(f"Part 1: {part1(vals)}")
    print(f"Part 2: {part2(vals)}")

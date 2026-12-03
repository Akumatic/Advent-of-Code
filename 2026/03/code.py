# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic
#
# https://adventofcode.com/2026/day/3

def read_file(filename: str = "input.txt") -> list:
    with open(f"{__file__.rstrip('code.py')}{filename}", "r") as f:
        return [[1 if x == "#" else 0 for x in line.strip() ] for line in f.readlines()]

def get_coordinates(input_list: list[list]) -> set[tuple]:
    return set(
        (x, y)
        for y, _ in enumerate(input_list)
        for x, char in enumerate(input_list[y])
        if char
    )

def get_squares(coordinates: set[tuple], rotation: bool) -> int:
    found: set = set()
    for position in coordinates:
        find_unique_squares(found, position, coordinates, rotation)
    return len(found)

def find_unique_squares(found, pos: tuple, coordinates: list, rotation: bool) -> None:
    for x, y in coordinates:
        if pos[0] == x and pos[1] == y:
            continue
        if pos[0] > x or pos[1] > y:
            continue

        d_x: int = x - pos[0]
        d_y: int = y - pos[1]
        if not rotation and d_x != 0  and d_y != 0:
            continue

        checks: tuple = (
            (pos[0], pos[1]),
            (x, y), # pos[0] + d_x, pos[1] + d_y
            (pos[0] + d_x - d_y, pos[1] + d_y + d_x),
            (pos[0] - d_y, pos[1] + d_x)
        )

        if all(check in coordinates for check in checks):
            square: tuple = tuple(sorted(checks))
            if square not in found:
                found.add(square)

def part1(vals: list) -> int:
    return get_squares(vals, rotation=False)

def part2(vals: list) -> int:
    return get_squares(vals, rotation=True)

if __name__ == "__main__":
    vals: list = read_file()
    vals = get_coordinates(vals)
    print(f"Part 1: {part1(vals)}")
    print(f"Part 2: {part2(vals)}")

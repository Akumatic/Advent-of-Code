# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic
#
# https://adventofcode.com/2026/day/6

def read_file(filename: str = "input.txt") -> list[str]:
    with open(f"{__file__.rstrip('code.py')}{filename}", "r") as f:
        return [line.strip() for line in f.readlines()]

def get_neighbors(mapping: list[str]) -> dict:
    result: dict = dict()
    for instruction in mapping:
        ins_split = instruction.split('-')
        center: int = int(ins_split[0])
        neighbors: set = set(int(x) for x in ins_split[1].split(','))

        for neighbor in neighbors:
            result.setdefault(center, set()).add(neighbor)
            result.setdefault(neighbor, set()).add(center)

    return result

def determine_neighbor_type(neighbors: dict) -> tuple[dict, dict, dict]:
    corners: dict = dict()
    edges: dict = dict()
    middles: dict = dict()
    for n in neighbors:
        match len(neighbors[n]):
            case 2:
                corners[n] = neighbors[n]
            case 3:
                edges[n] = neighbors[n]
            case 4:
                middles[n] = neighbors[n]
            case _:
                raise Exception
    return (corners, edges, middles)

def assemble_grid(mapping: list[str]) -> list[list[int]]:
    corners, edges, middles = determine_neighbor_type(get_neighbors(mapping))
    size: int = 2 + len(edges) // 4
    grid = [[None for _ in range(size)] for _ in range(size)]
    fill_edges(grid, corners, edges)
    fill_middle(grid, middles)
    return grid

def fill_edges(grid: list[list[int]], corners: dict, edges: dict) -> None:
    size: int = len(grid)
    corners = corners.copy()
    edges = edges.copy()

    dirs = ((1,0), (0,1), (-1,0), (0,-1))
    dir_idx = 0
    previous = list(corners.keys())[0]
    grid[0][0] = previous
    corners.pop(previous)
    x, y = 1, 0

    for i in range(1, (size - 1) * 4):
        options = corners if i % (size - 1) ==  0 else edges

        for o in options:
            if previous in options[o]:
                previous = o
                options.pop(previous)
                break
        grid[y][x] = previous

        # Next x/y coords
        next_x = x + dirs[dir_idx][0]
        next_y = y + dirs[dir_idx][1]
        if next_x < 0 or next_x == size or next_y < 0 or next_y == size:
            dir_idx += 1
        x += dirs[dir_idx][0]
        y += dirs[dir_idx][1]

def fill_middle(grid: list[list[int]], middles: dict) -> None:
    size: int = len(grid)
    middles = middles.copy()
    for y in range(1, size - 1):
        for x in range(1, size - 1):
            for m in middles:
                if grid[y - 1][x] in middles[m] and grid[y][x - 1] in middles[m]:
                    grid[y][x] = m
                    middles.pop(m)
                    break

def part1(grid: list[list[int]]) -> int:
    return grid[len(grid) // 2][len(grid) // 2]

def part2(grid: list[list[int]]) -> tuple[int, int]:
    pass

if __name__ == "__main__":
    mapping: list[str] = read_file()
    grid = assemble_grid(mapping)
    print(f"Part 1: {part1(grid)}")
    print(f"Part 2: {part2(grid)}")

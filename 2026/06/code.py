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

def get_coordinates(grid: list[list[int]], num: int) -> tuple[int, int] | None:
    size: int = len(grid)
    for y in range(size):
        for x in range(size):
            if num == grid[y][x]:
                return x, y
    return None

def find_offset(grid: list[list[int]], num: int, x: int, y: int) -> tuple[int, int]:
    nx, ny = get_coordinates(grid, num)
    return x - nx, y - ny

def rotate(grid: list[list[int]], iterations: int = 1):
    result: list[list[int]] = grid
    for _ in range(iterations):
        result = [list(row) for row in zip(*result[::-1])]
    return result

def mirror(grid: list[list[int]]):
    return [line[::-1] for line in grid]

def part1(grid: list[list[int]]) -> int:
    return grid[len(grid) // 2][len(grid) // 2]

def part2(
        grid: list[list[int]],
        target: int = 2026,
        checks: tuple[tuple[int]] = ((1,47,30), (2,29,59), (3,56,35))
    ) -> str:
    for g in (grid, mirror(grid)):
        for i in range(4):
            cur_grid = rotate(g, iterations=i)
            ox, oy = find_offset(cur_grid, *checks[0])
            if all(get_coordinates(cur_grid, c[0]) == (c[1] - ox, c[2] - oy) for c in checks):
                tx, ty = get_coordinates(cur_grid, target)
                return f"{tx + ox},{ty + oy}"

if __name__ == "__main__":
    mapping: list[str] = read_file()
    grid = assemble_grid(mapping)
    print(f"Part 1: {part1(grid)}")
    print(f"Part 2: {part2(grid)}")

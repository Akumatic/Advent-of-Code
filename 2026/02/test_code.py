# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Akumatic

from code import rearrange, part1, part2

def test():
    assert part1("o") == 1
    assert part1("r") == 6
    assert part1("roygbv") == 11
    assert part1("vbgyor") == 30
    assert part1("vvvvvv") == 35
    print("Passed Part 1")
    assert rearrange("rybryb") == "rrbbyy"
    assert rearrange("vrvbvg") == "rvvvbg"
    assert part2("groovyyoyo") == 55
    assert part2("roygbvroygbvroygbv") == 103
    print("Passed Part 2")

if __name__ == "__main__":
    test()

from aoc.year2026.day01 import solve_part1, solve_part2

EXAMPLE = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def test_part1_example():
    assert solve_part1(EXAMPLE) == 186276  # Replace None with the example answer


def test_part2_example():
    assert solve_part2(EXAMPLE) == 193050  # Replace None with the example answer

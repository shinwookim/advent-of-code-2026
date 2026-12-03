from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

SOLUTION = """def solve_part1(data: str) -> int:
    # TODO: implement Part 1
    raise NotImplementedError


def solve_part2(data: str) -> int:
    # TODO: implement Part 2
    return 0 # Not raising error to allow part 1 to run
"""

TEST = '''from aoc.year{year}.day{day:02d} import solve_part1, solve_part2

EXAMPLE = """"""  # Paste the official example input here


def test_part1_example():
    assert solve_part1(EXAMPLE) == None  # Replace None with the example answer


def test_part2_example():
    assert solve_part2(EXAMPLE) == None  # Replace None with the example answer
'''


def generate_solution(year: int, day: int):
    if day not in range(1, 26):
        raise SystemError(f"Invalid date: {day} is not a valid Advent D-date.")

    package = ROOT / "src" / "aoc" / f"year{year}"
    tests = ROOT / "tests"
    inputs = ROOT / "inputs" / str(year)

    package.mkdir(parents=True, exist_ok=True)
    tests.mkdir(exist_ok=True)
    inputs.mkdir(parents=True, exist_ok=True)

    (package / "__init__.py").touch(exist_ok=True)
    solution = package / f"day{day:02d}.py"
    test = tests / f"test_{year}_day{day:02d}.py"
    input_file = inputs / f"day{day:02d}.txt"

    for path, content in (
        (solution, SOLUTION),
        (test, TEST.format(year=year, day=day)),
        (input_file, ""),
    ):
        if path.exists():
            print(f"Skipped existing {path.relative_to(ROOT)}")
        else:
            path.write_text(content, encoding="utf-8")
            print(f"Created {path.relative_to(ROOT)}")

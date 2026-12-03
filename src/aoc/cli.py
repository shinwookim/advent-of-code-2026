import argparse
import importlib
from datetime import date
from pathlib import Path

from src.aoc.generator import generate_solution
from src.aoc.util import prompt_yes_no


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an Advent of Code solution")
    parser.add_argument("year", type=int, nargs="?", help="Target year (e.g., 2026)")
    parser.add_argument("day", type=int, nargs="?", help="Target day (e.g., 1-25)")
    parser.add_argument("--input", type=Path, dest="input_path")

    args = parser.parse_args()

    if args.year is not None and args.day is not None:
        year, day = args.year, args.day
    else:
        today = date.today()
        year, month, day = today.year, today.month, today.day
        if month != 12:
            raise SystemExit(
                f"""Invalid Date: Using today's date as [year] and [day] was not provided by an argument, but today ({today}) is not December """
            )

    module_name = f"aoc.year{year}.day{day:02d}"
    try:
        solution = importlib.import_module(module_name)
    except ModuleNotFoundError as exc:
        print(f"Solution not found: {module_name}.")
        if prompt_yes_no(prompt="Create new solution?", default=True):
            generate_solution(year, day)
            try:
                solution = importlib.import_module(module_name)
            except ModuleNotFoundError as e:
                raise SystemExit(f"Solution not found: {module_name}.") from exc
        else:
            raise SystemExit(f"Solution not found: {module_name}.") from exc

    input_path = args.input_path or Path("inputs") / str(year) / f"day{day:02d}.txt"
    if not input_path.is_file():
        raise SystemExit(f"Input file not found: {input_path}")

    data = input_path.read_text(encoding="utf-8").rstrip("\n")
    for part in (1, 2):
        function = getattr(solution, f"solve_part{part}", None)
        if function is None:
            print(f"Part {part}: not implemented")
            continue
        print(f"Part {part}: {function(data)}")

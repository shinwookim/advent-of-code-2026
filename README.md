# Advent of Code (Python)

My workspace for Advent of Code (Python).

## Setup

```bash
python -m venv .venv

# macOS/Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

```bash
python -m pip install -e ".[dev]"
```

## Create an empty solution

```bash
# On each day:
python -m aoc

# Specific day (e.g., 2026.12.02):
python -m aoc 2026 2
```

This creates:

- `src/aoc/year2026/day02.py`
- `tests/test_2026_day02.py`
- `inputs/2026/day02.txt`

## Solve and run

Each solution receives the complete input as a string:

```python
def solve_part1(data: str) -> int:
    ...

def solve_part2(data: str) -> int:
    ...
```

Run both parts:

```bash
python -m aoc 2026 2
```

Use another input file:

```bash
python -m aoc 2026 2 --input path/to/input.txt
```

Run tests:

```bash
pytest
pytest tests/test_2026_day01.py -q
```

from collections import Counter


def solve_part1(data: str, n: int = 3) -> int:
    ids = data.split()
    counts = Counter(ids)
    prod = 1
    for id, _ in counts.most_common(n):
        prod *= int(id)
    return prod


def solve_part2(data: str, n: int = 3) -> int:
    ids = data.split()
    counts = Counter(ids)
    prod = 1
    for id, _ in counts.most_common()[-n:]:
        prod *= int(id)
    return prod

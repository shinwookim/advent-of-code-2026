def parse_input(data: str) -> list[list[str]]:
    grid = []
    for row in data.split():
        gridRow: list[str] = list(row)
        grid.append(gridRow)
    return grid


def solve_part1(data: str) -> int:
    grid = parse_input(data)
    assert len(grid) == len(grid[0])

    n, cnt = len(grid), 0
    for di in range(1, n):
        for i in range(n - di):
            for j in range(n - di):
                if (
                    grid[i][j]
                    == grid[i][j + di]
                    == grid[i + di][j]
                    == grid[i + di][j + di]
                    == "#"
                ):
                    cnt += 1
    return cnt


def solve_part2(data: str) -> int:
    grid = parse_input(data)
    assert len(grid) == len(grid[0])

    n, cnt = len(grid), 0
    for i in range(n):
        for j in range(n):
            if grid[i][j] == "#":
                for di in range(1, n):
                    for d1 in range(di):
                        d2 = di - d1
                        if (
                            i + d1 + d2 < n
                            and j - d2 >= 0
                            and j + d1 < n
                            and 0 <= j + d1 - d2 < n
                        ) and grid[i + d1][j - d2] == grid[i + d2][j + d1] == grid[
                            i + d1 + d2
                        ][j + d1 - d2] == "#":
                            cnt += 1
    return cnt

def solve_part1(data: str) -> int:
    def minReplace(i, pattern: list[str]) -> int:

        # Base case: reached the end of string
        if i == len(line):
            return len(pattern)

        p_i = i % len(pattern)

        opt1, opt2 = len(line), len(line)

        # Continue matching existing pattern
        if line[i] == pattern[p_i] or line[i] == "?" or pattern[p_i] == "?":
            old_v = pattern[p_i]
            if pattern[p_i] == "?":
                pattern[p_i] = line[i]
            opt1 = minReplace(i + 1, pattern)
            pattern[p_i] = old_v

        # Attempt with new pattern line[0..i]
        pattern = list(line[: i + 1])
        opt2 = minReplace(i + 1, pattern)

        return min(opt1, opt2)

    total = 0
    for line in data.split():
        total += minReplace(1, [line[0]])
    return total


def solve_part2(data: str) -> int:
    data = "".join(data.splitlines())

    # For each pattern = data[0..p]
    for p in range(1, len(data) + 1):
        pattern = list(data[:p])
        is_valid = True

        for i in range(p, len(data)):
            if data[i] != pattern[i % p] and data[i] != "?":
                if pattern[i % p] == "?":
                    pattern[i % p] = data[i]
                else:
                    is_valid = False
                    break

        if is_valid:
            return p

    return len(data)

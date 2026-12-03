from collections import Counter, defaultdict

waypoints = ["r", "o", "y", "g", "b", "v"]


def solve_part1(data: str) -> int:
    pointToPoint = defaultdict(dict)
    for i in range(len(waypoints)):
        for j in range(len(waypoints)):
            a, b = waypoints[i], waypoints[j]
            if i < j:
                pointToPoint[a][b] = j - i
            elif i > j:
                pointToPoint[a][b] = len(waypoints) - i + j
            else:
                pointToPoint[a][b] = len(waypoints)
    curr_pos, steps = "r", 0
    for target in data:
        steps += pointToPoint[curr_pos][target]
        curr_pos = target
    return steps


def solve_part2(data: str) -> int:
    targets = Counter(data)
    pointToPoint = defaultdict(dict)
    candidateList = defaultdict(list)

    for i in range(len(waypoints)):
        for j in range(len(waypoints)):
            a, b = waypoints[i], waypoints[j]
            if i < j:
                pointToPoint[a][b] = j - i
            elif i > j:
                pointToPoint[a][b] = len(waypoints) - i + j
            else:
                pointToPoint[a][b] = len(waypoints)

    # Build candidate list
    for i in range(len(waypoints)):
        for j in range(i, -1, -1):
            candidateList[waypoints[i]].append(waypoints[j])
        for j in range(len(waypoints) - 1, i, -1):
            candidateList[waypoints[i]].append(waypoints[j])

    curr_pos, steps = "r", 0

    while targets:
        # Get Best Candidate
        target = candidateList[curr_pos][0]
        while target not in targets:
            candidateList[curr_pos].pop(0)
            target = candidateList[curr_pos][0]

        steps += pointToPoint[curr_pos][target]
        curr_pos = target
        targets[target] -= 1

        targets = +targets  # '+' ignore zeros and negatives
    return steps

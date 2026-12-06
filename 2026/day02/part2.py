import sys
from collections import Counter

WAYPOINT_PATTERN = 'roygbv'
N = len(WAYPOINT_PATTERN)


def solve(problem) -> int:
    counts = Counter(problem)
    distance = N * sum(counts.values())
    colors_indices = sorted(map(lambda i: WAYPOINT_PATTERN.index(i) or N, counts.keys()), reverse=True)
    print(''.join(WAYPOINT_PATTERN[i%N] for i in colors_indices))
    for i in range(len(colors_indices) - 1):
        adjust = (colors_indices[i] - colors_indices[i+1]) % N
        print(WAYPOINT_PATTERN[colors_indices[i]%N], WAYPOINT_PATTERN[colors_indices[i-1]%N], adjust)
        distance -= adjust
    return distance

def parse() -> str:
    return sys.stdin.read().strip()

if __name__ == '__main__':
    print(solve(parse()))
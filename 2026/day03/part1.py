import sys
from typing import Sequence

TREE = '#'

def parse() -> list[str]:
    return [line.strip() for line in sys.stdin]

def corners(i: int, j: int, size: int) -> Sequence[tuple[int, int]]:
    return (
        (i, j),
        (i + size, j),
        (i, j + size),
        (i + size, j + size)
    )

def is_square(problem: list[str], i: int, j: int, size: int) -> bool:
    return all(problem[ci][cj] == TREE for ci, cj in corners(i, j, size))

def solve(problem: list[str]) -> int:
    n = len(problem)
    result = 0
    for size in range(1, n-1):
        for i in range(n - size):
            for j in range(n - size):
                result += is_square(problem, i, j, size)
    return result

if __name__ == '__main__':
    print(solve(parse()))
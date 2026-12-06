import sys
from typing import Sequence

TREE = '#'

def parse() -> list[str]:
    return [line.strip() for line in sys.stdin]

def rotate90(di: int, dj) -> tuple[int, int]:
    return dj, -di

def find_next_corner_candidates(problem: list[str], i: int, j) -> Sequence[tuple[int, int]]:
    n = len(problem)
    for ci in range(i, n):
        for cj in range(j+1, n):
            if problem[ci][cj] == TREE:
                yield ci, cj

def remaining_square_corners(i: int, j:int, ci:int, cj:int) -> Sequence[tuple[int, int]]:
    di = ci - i
    dj = cj - j

    rdi, rdj = rotate90(di, dj)
    ci2 = ci + rdi
    cj2 = cj + rdj

    rrdi, rrdj = rotate90(rdi, rdj)
    ci3 = ci2 + rrdi
    cj3 = cj2 + rrdj

    return (
        (ci2, cj2),
        (ci3, cj3)
    )

def is_tree(problem: list[str], i: int, j: int) -> bool:
    n = len(problem)
    return 0 <= i < n and 0 <= j < n and problem[i][j] == TREE

def is_square(problem: list[str], i: int, j:int, ci:int, cj:int) -> bool:
    return all(is_tree(problem, ti, tj) for ti, tj in remaining_square_corners(i, j, ci, cj))

def solve(problem: list[str]) -> int:
    n = len(problem)
    result = 0
    for i in range(n):
        for j in range(n):
            if problem[i][j] == TREE:
                for ci, cj in find_next_corner_candidates(problem, i, j):
                    result += is_square(problem, i, j, ci, cj)
    return result

if __name__ == '__main__':
    print(solve(parse()))
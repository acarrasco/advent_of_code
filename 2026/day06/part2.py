import sys
from collections import defaultdict
from math import inf
from itertools import combinations

ADJACENCY = (
    (0, 1),
    (1, 0),
    (0, -1),
    (-1, 0)
)

def parse() -> Iterable[tuple[int, tuple[int]]]:
    lines = sys.stdin.readlines()
    for line in lines:
        first, rest = line.strip().split('-')
        yield int(first), tuple(map(int, rest.split(',')))

def placed_neighbors(grid: list[list[int]], i: int, j: int) -> tuple[int]:
    res = []
    n = len(grid)
    for di, dj in ADJACENCY:
        ni = i + di
        nj = j + dj
        if 0 <= ni < n and 0 <= nj < n and grid[ni][nj]:
            res.append(grid[ni][nj])
    return tuple(sorted(res))

def place_lights(edges: tuple[tuple[int, tuple[int]]]) -> tuple[list[list[int]], dict[int, tuple[int, int]]]:
    normalized_edges = defaultdict(list)
    for src, dsts in edges:
        for dst in dsts:
            normalized_edges[src].append(dst)
            normalized_edges[dst].append(src)

    reverse_edges = defaultdict(list)
    for src, dsts in normalized_edges.items():
        for edges_to_keep in range(1, len(dsts)+1):
            for edges in combinations(dsts, edges_to_keep):
                reverse_edges[tuple(sorted(edges))].append(src)

    edges = len(normalized_edges)
    side = int(edges ** 0.5)
    grid = [[0] * side for _ in range(side)]
    
    corner = next(x for x in normalized_edges if len(normalized_edges[x]) == 2)

    grid[0][0] = corner
    grid[0][1] = normalized_edges[corner][0]
    grid[1][0] = normalized_edges[corner][1]
    placed = {
        corner: (0, 0),
        normalized_edges[corner][0]: (0, 1),
        normalized_edges[corner][1]: (1, 0),
    }

    for i in range(side):
        for j in range(side):
            if not grid[i][j]:
                neighbors = placed_neighbors(grid, i, j)
                candidates = []
                for edge in reverse_edges[neighbors]:
                    if edge not in placed:
                        candidates.append(edge)
                candidate = min(candidates, key=lambda x: len(normalized_edges[x]))
                grid[i][j] = candidate
                placed[candidate] = i, j

    return grid, placed

def rotate_90(side: int, coordinate: tuple[int, int]) -> tuple[int, int]:
    i, j = coordinate
    return j, side - i

def solve(edges: tuple[tuple[int, tuple[int]]]) -> str:
    grid, placed = place_lights(edges)
    side = len(grid)

    fixed_lights = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    for rotations in range(4):
        for flip_x in (True, False):
            for flip_y in (True, False):
                def transform(coordinate):
                    for _ in range(rotations):
                        coordinate = rotate_90(side, coordinate)
                    
                    if flip_x:
                        i, j = coordinate
                        coordinate = side - i, j
                    if flip_y:
                        i, j = coordinate
                        coordinate = i, side - j

                    return coordinate

                def orientation_match():
                    for fixed_a in fixed_lights:
                        for fixed_b in fixed_lights:
                            tpai, tpaj = transform(placed[fixed_a])
                            tpbi, tpbj = transform(placed[fixed_b])
                            fai, faj = fixed_lights[fixed_a]
                            fbi, fbj = fixed_lights[fixed_b]
                            tdi = tpai - tpbi
                            tdj = tpaj - tpbj
                            fdi = fai - fbi
                            fdj = faj - fbj
                            if tdi != fdi or tdj != fdj:
                                return False

                    return fai - tpai, faj - tpaj

                if delta := orientation_match():
                    di, dj = delta
                    i, j = transform(placed[2026])
                    return f'{di + i},{dj + j}'


if __name__ == '__main__':
    problem = tuple(parse())
    print(solve(problem))

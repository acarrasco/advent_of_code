import sys

WAYPOINT_PATTERN = 'roygbv'


def nearest_color_distance(color: str, position: int) -> int:
    d = 1
    n = len(WAYPOINT_PATTERN)

    while WAYPOINT_PATTERN[(position + d) % n] != color:
        d += 1

    return d

def solve(input: str) -> int:
    current_position = 0
    for color in input:
        current_position += nearest_color_distance(color, current_position)
    return current_position

def parse() -> str:
    return sys.stdin.read().strip()

if __name__ == '__main__':
    print(solve(parse()))
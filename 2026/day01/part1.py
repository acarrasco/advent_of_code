import sys
from collections import Counter

def parse() -> list[int]:
    return map(int, sys.stdin)

def solve(input: list[int]) -> int:
    counts = Counter(input)
    result = 1
    for i, _ in counts.most_common(3):
        result *= i
    return result

if __name__ == '__main__':
    print(solve(parse()))

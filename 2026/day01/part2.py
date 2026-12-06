import sys
from collections import Counter
import heapq 

def parse() -> list[int]:
    return map(int, sys.stdin)

def solve(input: list[int]) -> int:
    counts = Counter(input)
    smallest = heapq.nsmallest(3, counts.items(), key=lambda x: x[1])
    result = 1
    for i, _ in smallest:
        result *= i
    return result

if __name__ == '__main__':
    print(solve(parse()))

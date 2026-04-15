import sys
from collections import Counter

input = sys.stdin.readline


def solve():
    n, K = map(int, input().split())
    a = list(map(int, input().split()))

    freq = Counter(a)

    if K == 0:
        print(sum(v * (c % 2) for v, c in freq.items()))
        return

    visited = set()
    total = 0

    for x in freq:
        if x in visited:
            continue

        y = x ^ K
        visited.add(x)
        visited.add(y)

        cx = freq[x]
        cy = freq.get(y, 0)

        if x == y:
            total += x if cx % 2 == 1 else 0
            continue

        # contribution(v, c) = v if c is odd, else 0
        def contrib(v, c):
            return v if c % 2 == 1 else 0

        # 4 possible combinations of (keep/flip x's) x (keep/flip y's)
        best = max(
            contrib(x, cx) + contrib(y, cy),         # keep x, keep y
            contrib(x, cx + cy) + contrib(y, 0),     # keep x, flip y → x
            contrib(x, 0) + contrib(y, cx + cy),     # flip x → y, keep y
            contrib(x, cy) + contrib(y, cx),         # flip both (swap counts)
        )
        total += best

    print(total)


solve()

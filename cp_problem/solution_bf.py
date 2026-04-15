import sys
from collections import Counter
from itertools import product

input = sys.stdin.readline


def score(b):
    cnt = Counter()
    total = 0
    for x in b:
        sign = 1 if cnt[x] % 2 == 0 else -1
        total += sign * x
        cnt[x] += 1
    return total


def solve():
    n, K = map(int, input().split())
    a = list(map(int, input().split()))

    freq = Counter(a)
    distinct = list(freq.keys())

    best = float('-inf')
    for choices in product([0, 1], repeat=len(distinct)):
        # choices[i] = 0: keep distinct[i], 1: flip distinct[i]
        final = []
        for i, x in enumerate(distinct):
            val = x ^ K if choices[i] == 1 else x
            final.extend([val] * freq[x])
        s = score(final)
        if s > best:
            best = s

    print(best)


solve()

#!/usr/bin/env python3
"""
Test case generator for XOR Bracket Score problem.
Usage: python3 generator.py <seed> [n] [max_val] [max_K]
"""
import random
import sys


def generate(seed, n=None, max_val=10**9, max_K=10**9):
    random.seed(seed)
    if n is None:
        n = random.randint(1, 10)
    K = random.randint(0, max_K)
    a = [random.randint(0, max_val) for _ in range(n)]
    print(n, K)
    print(*a)


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    n = int(sys.argv[2]) if len(sys.argv) > 2 else None
    max_val = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    max_K = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
    generate(seed, n, max_val, max_K)

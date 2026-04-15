# XOR Bracket Score

## Problem Summary

Given an array and K, all elements sharing the same original value must make the
same choice (keep or flip to value XOR K). Maximize the total score where each
value contributes positively on odd occurrences and negatively on even occurrences.

## Key Insight

Score = sum of v * (count(v) % 2). For each pair of interacting original values
(x, x XOR K), evaluate all 4 combinations of keep/flip decisions and pick the best.

## Files

| File | Description |
|---|---|
| problem.md | Full problem statement |
| solution.py | Optimal O(n) solution |
| solution_bf.py | Brute force for validation |
| solution.md | Algorithm explanation |
| idea.md | Problem design notes |
| requirements.json | Time (2s) and memory (256MB) limits |
| generator.py | Random test case generator |
| test_cases/1-10 | 10 test cases, all designed to fail Qwen |
| qwen/run_01-03.py | Three Qwen attempts, all fail every test |
| qwen/conversations.md | Qwen session links and summaries |

## Running

```bash
# Optimal solution
python solution.py < test_cases/1.in

# Brute force (small inputs only)
python solution_bf.py < test_cases/1.in

# Generate random test
python generator.py 42 10 1000 100
```

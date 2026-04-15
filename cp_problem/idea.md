# Problem Idea

## Starting Point

The base idea was a simple XOR flip scoring problem: given an array and K,
each element independently chooses to keep its value or XOR with K, and the
score alternates +/- per occurrence of each value.

That version was too easy — Qwen solved it correctly every time by grouping
elements into canonical pairs and applying even/odd count logic.

## The Twist

The key change was adding a group constraint: **all elements sharing the same
original value must make the same choice**. This breaks the per-element reasoning
that makes the simpler version easy.

Now, when original value `x` and `x XOR K` both appear in the array, their
decisions interact. Flipping all x's sends cx elements to y, which changes y's
count parity and therefore its contribution. There are 4 possible combinations
to evaluate, not 2.

## Why This Trips Up Qwen

Qwen consistently makes one of two mistakes:

1. Treats each element independently (ignores the group constraint entirely)
2. Correctly groups by original value but merges cx and cy into a single pool,
   effectively ignoring that x-group and y-group have separate flip decisions

The correct approach — evaluating all 4 combinations per interacting pair — is
the insight that Qwen misses.

## Rejected Variants

- **Sort-based scoring**: too easy, Qwen solves it with a simple sort + greedy
- **Prefix XOR frequency**: reduces to known trie-based problems
- **Per-element independent flip**: the base version Qwen solves correctly

## Final Difficulty

The problem sits at Div2-C / Div1-B level. The score reduction to
`sum of v * (count % 2)` is a necessary first step, and the 4-case pair
analysis is the crux that separates correct from incorrect solutions.

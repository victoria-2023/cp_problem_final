# Solution Explanation

## Key Observation

The score of any array equals the sum of `v * (count(v) % 2)` across all distinct values.
In other words, a value contributes itself if it appears an odd number of times, and 0 if even.
Pairs of the same value always cancel out.

## Group Constraint

Unlike the naive version of this problem, all elements sharing the same **original** value
must make the same choice — either all keep their value, or all flip to `value XOR K`.

This means we cannot treat each element independently. We must reason about each distinct
original value as a unit.

## Pair Interaction

For each distinct original value `x`, its flip target is `y = x XOR K`.
If `y` also appears in the original array, the choices for `x`-group and `y`-group interact,
because flipping `x`-group sends `cx` elements to `y`, changing `y`'s total count.

There are exactly 4 combinations to consider for each interacting pair `(x, y)`:

1. Keep x's at x, keep y's at y → contribution: `contrib(x, cx) + contrib(y, cy)`
2. Keep x's at x, flip y's to x → contribution: `contrib(x, cx + cy) + contrib(y, 0)`
3. Flip x's to y, keep y's at y → contribution: `contrib(x, 0) + contrib(y, cx + cy)`
4. Flip x's to y, flip y's to x → contribution: `contrib(x, cy) + contrib(y, cx)`

Where `contrib(v, c) = v if c is odd else 0`.

Pick the maximum of these 4.

## Algorithm

```python
for each unvisited original value x:
    y = x XOR K
    cx = count of x in original array
    cy = count of y in original array (0 if absent)
    
    if x == y (K=0):
        total += x if cx is odd else 0
    else:
        total += max of the 4 combinations above
```

## Complexity

- Time: O(n) average using a hash map
- Space: O(n)

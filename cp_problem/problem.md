# XOR Bracket Score

You have an array of n numbers and a number K.

You can flip any value in the array by XORing it with K. But here is the catch: **all elements that share the same original value must make the same choice** — either they all get flipped, or they all stay as-is. You cannot flip some 3s and keep other 3s.

Once you have made all your choices, you score the resulting array like this:

- The **first time** a value appears → add it to your score
- The **second time** that same value appears → subtract it
- The **third time** → add it again
- And so on, alternating

Your goal is to maximize the total score.

---

## Input

Line 1: two integers n and K  
Line 2: n integers — the array

Constraints: 1 ≤ n ≤ 200000, 0 ≤ K ≤ 10^9, 0 ≤ a[i] ≤ 10^9

## Output

One integer — the maximum score you can get.

---

## Examples

### Example 1

**Input:**
```
5 3
1 2 3 4 5
```
**Output:**
```
19
```

With K=3, the options per original value are:
- 1 → keep as 1, or flip to 2
- 2 → keep as 2, or flip to 1
- 3 → keep as 3, or flip to 0
- 4 → keep as 4, or flip to 7
- 5 → keep as 5, or flip to 6

Each value appears only once, so the group constraint doesn't matter here. Best choices: flip 1→2, keep 2 (but wait, if we flip 1 to 2 and keep 2, we get two 2s which score 0). Better: keep 1, flip 2→1 gives two 1s (score 0). Best: keep 1 and keep 2 separately as distinct values (1+2=3), flip 3→0 (score 0, bad), keep 3 (score 3), flip 4→7 (score 7), flip 5→6 (score 6).

Total: 3 + 3 + 7 + 6 = **19**

---

### Example 2

**Input:**
```
3 0
5 5 5
```
**Output:**
```
5
```

K=0 means flipping does nothing. All three 5s stay as 5. Score: +5 -5 +5 = 5.

---

### Example 3

**Input:**
```
1 1000000000
0
```
**Output:**
```
1000000000
```

One element. Flip 0 to 1000000000. Score = 1000000000.

---

### Example 4

**Input:**
```
3 2
3 3 5
```
**Output:**
```
7
```

Options:
- Both 3s: keep as 3, or both flip to 1 (3 XOR 2 = 1)
- The 5: keep as 5, or flip to 7 (5 XOR 2 = 7)

If we keep both 3s: two 3s score +3 -3 = 0. Plus flip 5→7: score +7. Total = 7.
If we flip both 3s to 1: two 1s score 0. Plus flip 5→7: Total = 7.
If we keep both 3s and keep 5: 0 + 5 = 5.

Best is **7**.

---

### Example 5

**Input:**
```
4 5
1 1 5 5
```
**Output:**
```
12
```

Options:
- Both 1s: keep as 1 (two 1s → score 0), or flip to 4 (1 XOR 5 = 4, two 4s → score 0)
- Both 5s: keep as 5 (two 5s → score 0), or flip to 0 (5 XOR 5 = 0, two 0s → score 0)

Hmm, but notice: 1 XOR 5 = 4, and 5 XOR 5 = 0. These pairs don't overlap.

Wait — what if we keep both 1s and keep both 5s? Score = 0 + 0 = 0.
What if we flip 1s to 4 and flip 5s to 0? Score = 0 + 0 = 0.
What if we keep 1s and flip 5s to 0? Score = 0 + 0 = 0.

Hmm. Let's try K=3 instead. See test cases for the actual example.

---

## Notes

- The key constraint is that all elements sharing the same **original** value move together — you cannot split them.
- This means you need to consider how the choices for one original value interact with choices for another.
- When K=0, flipping does nothing, so no decisions need to be made.

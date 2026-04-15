import sys
from collections import Counter

def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:]))
    
    counts = Counter(arr)
    
    # If K=0, flipping does nothing. Score is sum of values with odd counts.
    if K == 0:
        print(sum(v for v, c in counts.items() if c % 2 == 1))
        return

    visited = set()
    total_score = 0
    
    # Iterate over each distinct original value
    for v in counts:
        if v in visited:
            continue
            
        u = v ^ K
        visited.add(v)
        visited.add(u)  # Mark both to avoid double-processing the same pair
        
        # Get parities of counts (0 for even, 1 for odd)
        pv = counts[v] & 1
        pu = counts.get(u, 0) & 1
        
        if pv and pu:
            # Both odd: we'll end up with both values having odd counts
            total_score += v + u
        elif pv or pu:
            # Exactly one odd: route it to the larger value
            total_score += max(v, u)
        # else: both even → contributes 0
            
    print(total_score)

if __name__ == "__main__":
    solve()
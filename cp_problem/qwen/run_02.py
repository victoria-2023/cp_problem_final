import sys
from collections import Counter

def solve() -> None:
    # Fast I/O
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    K = int(input_data[1])
    a = list(map(int, input_data[2:2+n]))
    
    freq = Counter(a)
    visited = set()
    total_score = 0
    
    for x in freq:
        if x in visited:
            continue
            
        y = x ^ K
        visited.add(x)
        visited.add(y)
        
        cx = freq[x]
        cy = freq.get(y, 0)
        
        # Edge case: K = 0, flipping does nothing
        if x == y:
            total_score += (cx % 2) * x
            continue
            
        # Option 1: Keep both values separate (or flip both, which just swaps counts)
        opt1 = (cx % 2) * x + (cy % 2) * y
        
        # Option 2: Merge all occurrences into x (keep x, flip y)
        opt2 = ((cx + cy) % 2) * x
        
        # Option 3: Merge all occurrences into y (flip x, keep y)
        opt3 = ((cx + cy) % 2) * y
        
        total_score += max(opt1, opt2, opt3)
        
    print(total_score)

if __name__ == "__main__":
    solve()
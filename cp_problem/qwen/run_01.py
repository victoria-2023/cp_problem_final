import sys
from collections import Counter

def solve() -> None:
    # Fast I/O for large inputs
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    iterator = iter(input_data)
    n = int(next(iterator))
    K = int(next(iterator))
    
    # Read array elements
    arr = [int(next(iterator)) for _ in range(n)]

    # Count frequencies of each original value
    freq = Counter(arr)
    visited = set()
    total_score = 0

    for u in freq:
        if u in visited:
            continue

        v = u ^ K
        cu = freq[u]
        cv = freq.get(v, 0)

        if u == v:
            # K == 0: flipping does nothing
            if cu & 1:
                total_score += u
        else:
            # Parity flags (1 if odd count, 0 if even)
            pu = cu & 1
            pv = cv & 1
            p_sum = (cu + cv) & 1

            # 4 possible configurations for the pair {u, v}
            s00 = pu * u + pv * v      # Keep u, Keep v
            s01 = p_sum * u            # Keep u, Flip v -> u
            s10 = p_sum * v            # Flip u -> v, Keep v
            s11 = pv * u + pu * v      # Flip u -> v, Flip v -> u

            total_score += max(s00, s01, s10, s11)

        # Mark both as processed so we don't double-count the pair
        visited.add(u)
        visited.add(v)

    print(total_score)

if __name__ == "__main__":
    solve()
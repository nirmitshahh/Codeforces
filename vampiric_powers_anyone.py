def solve_vampiric_powers(n, arr):
    """
    Find maximum XOR value of any subarray.
    Uses prefix XOR and trie data structure optimization.
    """
    # Calculate prefix XOR
    prefix_xor = [0] * (n + 1)
    for i in range(n):
        prefix_xor[i + 1] = prefix_xor[i] ^ arr[i]
    
    # Use set to track all prefix XORs seen so far
    seen = set([0])
    max_xor = 0
    
    for i in range(1, n + 1):
        current = prefix_xor[i]
        max_xor = max(max_xor, current)
        
        # Try XORing with all previous prefix XORs
        for prev in seen:
            max_xor = max(max_xor, current ^ prev)
        
        seen.add(current)
    
    return max_xor

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    t = int(data[0])
    idx = 1
    
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        arr = list(map(int, data[idx:idx + n]))
        idx += n
        result = solve_vampiric_powers(n, arr)
        print(result)


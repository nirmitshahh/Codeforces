def solve_binary_string_minimizing(s, k):
    """
    Minimize binary string by swapping characters with limited operations.
    Uses greedy approach to move zeros to front.
    """
    n = len(s)
    s = list(s)
    
    # Find positions of zeros
    zero_positions = [i for i in range(n) if s[i] == '0']
    
    if not zero_positions:
        return ''.join(s)
    
    # Try to move each zero as far left as possible
    last_placed = -1
    
    for zero_idx in zero_positions:
        # Calculate how far left we can move this zero
        target_pos = last_placed + 1
        
        # We need to swap past ones, but limited by k
        moves_needed = zero_idx - target_pos
        moves_available = k
        
        actual_moves = min(moves_needed, moves_available)
        new_pos = zero_idx - actual_moves
        
        # Make sure we don't go past previous zero
        new_pos = max(new_pos, last_placed + 1)
        
        # Perform swaps
        for i in range(zero_idx, new_pos, -1):
            s[i], s[i - 1] = s[i - 1], s[i]
            k -= 1
        
        last_placed = new_pos
        
        if k <= 0:
            break
    
    return ''.join(s)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    q = int(data[0])
    idx = 1
    
    for _ in range(q):
        n = int(data[idx])
        k = int(data[idx + 1])
        idx += 2
        s = data[idx]
        idx += 1
        result = solve_binary_string_minimizing(s, k)
        print(result)


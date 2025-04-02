def solve_permutation_game(n, arr):
    """
    Determine winner of permutation game using dynamic programming.
    Each player moves to position based on current value.
    """
    # Convert to 0-indexed and find positions
    pos = [0] * (n + 1)
    for i in range(n):
        pos[arr[i]] = i
    
    # DP: can win from position i
    # True = winning position, False = losing position
    dp = [False] * n
    
    # Start from the end and work backwards
    for val in range(n, 0, -1):
        idx = pos[val]
        dp[idx] = False
        
        # Check all possible moves
        current_pos = idx
        while current_pos < n:
            next_pos = current_pos + arr[current_pos]
            if next_pos >= n:
                break
            if not dp[next_pos]:
                dp[idx] = True
                break
            current_pos = next_pos
        
        current_pos = idx
        while current_pos >= 0:
            next_pos = current_pos - arr[current_pos]
            if next_pos < 0:
                break
            if not dp[next_pos]:
                dp[idx] = True
                break
            current_pos = next_pos
    
    return dp

if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    result = solve_permutation_game(n, arr)
    output = ''.join('A' if win else 'B' for win in result)
    print(output)


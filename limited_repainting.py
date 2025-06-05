def solve_limited_repainting(n, k, s):
    """
    Maximize alternating pattern with limited repainting operations.
    Uses dynamic programming with state tracking.
    """
    # Try two patterns: starting with 'R' or starting with 'G'
    def solve_for_pattern(pattern):
        # DP[i][j] = minimum repaints for first i chars with j operations used
        INF = 10**9
        dp = [[INF] * (k + 1) for _ in range(n + 1)]
        dp[0][0] = 0
        
        for i in range(1, n + 1):
            expected_char = pattern[(i - 1) % 2]
            current_char = s[i - 1]
            
            for j in range(k + 1):
                # Don't repaint
                if current_char == expected_char:
                    dp[i][j] = min(dp[i][j], dp[i - 1][j])
                # Repaint (if we have operations left)
                if j > 0:
                    dp[i][j] = min(dp[i][j], dp[i - 1][j - 1] + (0 if current_char == expected_char else 1))
        
        min_repaints = INF
        for j in range(k + 1):
            min_repaints = min(min_repaints, dp[n][j])
        return min_repaints
    
    pattern1 = solve_for_pattern('RG')
    pattern2 = solve_for_pattern('GR')
    
    return min(pattern1, pattern2)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    t = int(data[0])
    idx = 1
    
    for _ in range(t):
        n = int(data[idx])
        k = int(data[idx + 1])
        idx += 2
        s = data[idx]
        idx += 1
        result = solve_limited_repainting(n, k, s)
        print(result)


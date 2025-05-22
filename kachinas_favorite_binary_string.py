def solve_binary_string(n, k, s):
    """
    Transform binary string to meet constraints using minimum operations.
    Uses dynamic programming with state tracking.
    """
    # Count zeros and ones
    zeros = s.count('0')
    ones = n - zeros
    
    if k == 0:
        return 0
    
    # DP[i][j] = minimum operations for prefix of length i with j zeros
    INF = 10**9
    dp = [[INF] * (n + 1) for _ in range(n + 1)]
    dp[0][0] = 0
    
    for i in range(1, n + 1):
        char = s[i - 1]
        for zeros_so_far in range(n + 1):
            # Don't change current character
            if char == '0' and zeros_so_far > 0:
                dp[i][zeros_so_far] = min(dp[i][zeros_so_far], dp[i - 1][zeros_so_far - 1])
            elif char == '1':
                dp[i][zeros_so_far] = min(dp[i][zeros_so_far], dp[i - 1][zeros_so_far])
            
            # Change current character
            if char == '1' and zeros_so_far > 0:
                dp[i][zeros_so_far] = min(dp[i][zeros_so_far], dp[i - 1][zeros_so_far - 1] + 1)
            elif char == '0':
                dp[i][zeros_so_far] = min(dp[i][zeros_so_far], dp[i - 1][zeros_so_far] + 1)
    
    # Find answer for each k
    answers = []
    for target_k in range(1, n + 1):
        min_ops = INF
        for zeros_count in range(n + 1):
            if abs(zeros_count - (n - zeros_count)) >= target_k:
                min_ops = min(min_ops, dp[n][zeros_count])
        answers.append(min_ops if min_ops < INF else -1)
    
    return answers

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
        results = solve_binary_string(n, k, s)
        print(' '.join(map(str, results)))


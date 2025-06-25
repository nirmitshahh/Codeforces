def solve_make_increasing(n, k, arr):
    """
    Make array strictly increasing with at most k operations.
    Uses dynamic programming with operation tracking.
    """
    INF = 10**18
    
    # DP[i][j] = minimum value at position i after j operations
    dp = [[INF] * (k + 1) for _ in range(n)]
    
    # Initialize first position
    for j in range(k + 1):
        if j == 0:
            dp[0][j] = arr[0]
        else:
            dp[0][j] = 1
    
    for i in range(1, n):
        for j in range(k + 1):
            # Try different number of operations at position i
            for ops_here in range(j + 1):
                if ops_here == 0:
                    new_val = arr[i]
                else:
                    new_val = arr[i] - ops_here
                
                # Find minimum previous value that works
                for prev_j in range(j - ops_here + 1):
                    prev_val = dp[i - 1][prev_j]
                    if new_val > prev_val:
                        dp[i][j] = min(dp[i][j], new_val)
    
    # Check if we can make it increasing
    min_ops = INF
    for j in range(k + 1):
        if dp[n - 1][j] < INF:
            min_ops = min(min_ops, j)
    
    return min_ops if min_ops < INF else -1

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
        arr = list(map(int, data[idx:idx + n]))
        idx += n
        result = solve_make_increasing(n, k, arr)
        print(result)


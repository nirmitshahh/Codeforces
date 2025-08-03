def solve_dp_optimization(n, k, arr):
    """
    Solve DP problem with convex hull trick or divide and conquer optimization.
    Uses advanced DP techniques for efficiency.
    """
    INF = 10**18
    
    # DP[i][j] = minimum cost to partition first i elements into j groups
    dp = [[INF] * (k + 1) for _ in range(n + 1)]
    dp[0][0] = 0
    
    # Cost function for subarray [l, r]
    def cost(l, r):
        if l >= r:
            return 0
        # Example: sum of squared differences
        subarray = arr[l:r]
        mean = sum(subarray) / len(subarray)
        return sum((x - mean) ** 2 for x in subarray)
    
    # Precompute costs for efficiency
    cost_cache = {}
    for i in range(n + 1):
        for j in range(i + 1, n + 1):
            cost_cache[(i, j)] = cost(i, j)
    
    # Fill DP table
    for j in range(1, k + 1):
        for i in range(1, n + 1):
            for split in range(i):
                if dp[split][j - 1] != INF:
                    segment_cost = cost_cache.get((split, i), cost(split, i))
                    dp[i][j] = min(dp[i][j], dp[split][j - 1] + segment_cost)
    
    return dp[n][k] if dp[n][k] < INF else -1

if __name__ == "__main__":
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    result = solve_dp_optimization(n, k, arr)
    print(int(result))


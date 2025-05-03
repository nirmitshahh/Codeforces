def solve_k_for_price_of_one(n, p, k, arr):
    """
    Maximize items bought with k-for-one pricing strategy.
    Uses dynamic programming with grouping optimization.
    """
    arr.sort()
    
    # DP[i] = minimum cost to buy first i items
    dp = [float('inf')] * (n + 1)
    dp[0] = 0
    
    for i in range(1, n + 1):
        # Option 1: Buy item i-1 alone
        dp[i] = dp[i - 1] + arr[i - 1]
        
        # Option 2: Buy items [i-k, i-1] together (if i >= k)
        if i >= k:
            # Pay for the most expensive item in the group
            dp[i] = min(dp[i], dp[i - k] + arr[i - 1])
    
    # Find maximum items we can buy within budget p
    max_items = 0
    for i in range(1, n + 1):
        if dp[i] <= p:
            max_items = i
    
    return max_items

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    t = int(data[0])
    idx = 1
    
    for _ in range(t):
        n = int(data[idx])
        p = int(data[idx + 1])
        k = int(data[idx + 2])
        idx += 3
        arr = list(map(int, data[idx:idx + n]))
        idx += n
        result = solve_k_for_price_of_one(n, p, k, arr)
        print(result)


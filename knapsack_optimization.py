def solve_knapsack_optimization(n, w, items):
    """
    Solve knapsack problem with large weight capacity.
    Uses dynamic programming with value-based approach.
    """
    # Items: (weight, value)
    max_value = sum(item[1] for item in items)
    
    # DP[i] = minimum weight to achieve value i
    INF = 10**18
    dp = [INF] * (max_value + 1)
    dp[0] = 0
    
    for weight, value in items:
        # Process backwards to avoid using same item twice
        for v in range(max_value, value - 1, -1):
            if dp[v - value] != INF:
                dp[v] = min(dp[v], dp[v - value] + weight)
    
    # Find maximum value achievable within weight limit
    answer = 0
    for v in range(max_value, -1, -1):
        if dp[v] <= w:
            answer = v
            break
    
    return answer

if __name__ == "__main__":
    n, w = map(int, input().split())
    items = []
    for _ in range(n):
        weight, value = map(int, input().split())
        items.append((weight, value))
    
    result = solve_knapsack_optimization(n, w, items)
    print(result)


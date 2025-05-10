def solve_travel_card(n, a, b, rides):
    """
    Minimize cost for travel using different ticket types.
    Uses dynamic programming with optimization.
    """
    INF = 10**18
    
    # DP[i] = minimum cost to cover first i rides
    dp = [INF] * (n + 1)
    dp[0] = 0
    
    for i in range(1, n + 1):
        # Option 1: Buy single ticket for ride i
        dp[i] = min(dp[i], dp[i - 1] + a)
        
        # Option 2: Buy 90-minute ticket (covers multiple rides)
        # Find last ride that can be covered
        time_limit = rides[i - 1] + 90
        j = i - 1
        while j < n and rides[j] < time_limit:
            j += 1
        dp[j] = min(dp[j], dp[i - 1] + b)
        
        # Option 3: Buy 1440-minute (1 day) ticket
        time_limit = rides[i - 1] + 1440
        j = i - 1
        while j < n and rides[j] < time_limit:
            j += 1
        dp[j] = min(dp[j], dp[i - 1] + 50)
    
    return dp[n]

if __name__ == "__main__":
    n = int(input())
    a, b = map(int, input().split())
    rides = []
    for _ in range(n):
        hour, minute = map(int, input().split(':'))
        time_minutes = hour * 60 + minute
        rides.append(time_minutes)
    
    result = solve_travel_card(n, a, b, rides)
    print(result)


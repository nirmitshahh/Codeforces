def solve_longest_cycle(n, c, a, b):
    """
    Find longest simple cycle in graph.
    Uses dynamic programming to track cycle lengths.
    """
    # DP[i] = longest cycle ending at node i
    dp = [0] * n
    
    # Start from first chain
    dp[0] = c[0]
    max_cycle = dp[0]
    
    for i in range(1, n):
        # Option 1: Start new cycle from node i
        new_cycle = c[i]
        
        # Option 2: Extend previous cycle
        # Cost to go from previous node to current
        if a[i] == b[i]:
            # Same node, just add the chain
            extend_cycle = dp[i - 1] + c[i]
        else:
            # Need to account for the edge between chains
            extend_cost = abs(a[i] - b[i])
            # We can either go through one path or the other
            path1 = a[i] + 1 + (c[i - 1] - b[i] - 1)
            path2 = b[i] + 1 + (c[i - 1] - a[i] - 1)
            min_path = min(path1, path2)
            extend_cycle = dp[i - 1] - min_path + c[i] + 1
        
        dp[i] = max(new_cycle, extend_cycle)
        max_cycle = max(max_cycle, dp[i])
    
    return max_cycle

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    t = int(data[0])
    idx = 1
    
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        c = list(map(int, data[idx:idx + n]))
        idx += n
        a = list(map(int, data[idx:idx + n]))
        idx += n
        b = list(map(int, data[idx:idx + n]))
        idx += n
        result = solve_longest_cycle(n, c, a, b)
        print(result)


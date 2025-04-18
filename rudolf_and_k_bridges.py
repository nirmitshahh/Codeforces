def solve_k_bridges(n, m, k, d, river):
    """
    Find minimum cost to build k bridges with at most d gaps between supports.
    Uses dynamic programming with sliding window minimum.
    """
    from collections import deque
    
    def min_cost_for_row(row):
        # DP[i] = minimum cost to reach column i
        dp = [float('inf')] * m
        dq = deque()
        
        # Can start from first column
        dp[0] = row[0] + 1
        
        dq.append(0)
        
        for i in range(1, m):
            # Remove indices that are too far
            while dq and dq[0] < i - d - 1:
                dq.popleft()
            
            if dq:
                dp[i] = dp[dq[0]] + row[i] + 1
            
            # Maintain deque for sliding window minimum
            while dq and dp[dq[-1]] >= dp[i]:
                dq.pop()
            dq.append(i)
        
        return dp[m - 1]
    
    costs = []
    for i in range(n):
        costs.append(min_cost_for_row(river[i]))
    
    # Find minimum sum of k consecutive costs
    current_sum = sum(costs[:k])
    min_sum = current_sum
    
    for i in range(k, n):
        current_sum = current_sum - costs[i - k] + costs[i]
        min_sum = min(min_sum, current_sum)
    
    return min_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    t = int(data[0])
    idx = 1
    
    for _ in range(t):
        n = int(data[idx])
        m = int(data[idx + 1])
        k = int(data[idx + 2])
        d = int(data[idx + 3])
        idx += 4
        
        river = []
        for i in range(n):
            row = list(map(int, data[idx:idx + m]))
            idx += m
            river.append(row)
        
        result = solve_k_bridges(n, m, k, d, river)
        print(result)


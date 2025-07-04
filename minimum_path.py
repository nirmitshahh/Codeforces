def solve_minimum_path(n, m, grid):
    """
    Find minimum path sum in grid with special move constraints.
    Uses dynamic programming with state tracking.
    """
    INF = 10**18
    
    # DP[i][j][k] = minimum cost to reach (i,j) with k special moves used
    # For simplicity, track with 2D DP and handle moves separately
    dp = [[INF] * m for _ in range(n)]
    dp[0][0] = grid[0][0]
    
    # Directions: right, down, and special diagonal move
    directions = [(0, 1), (1, 0)]
    special_dir = [(1, 1)]
    
    # Use BFS-like approach with priority queue
    from heapq import heappush, heappop
    
    pq = [(grid[0][0], 0, 0, 0)]  # (cost, row, col, special_moves)
    visited = set()
    
    while pq:
        cost, r, c, special = heappop(pq)
        
        if (r, c, special) in visited:
            continue
        visited.add((r, c, special))
        
        if r == n - 1 and c == m - 1:
            return cost
        
        # Regular moves
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m:
                new_cost = cost + grid[nr][nc]
                if new_cost < dp[nr][nc]:
                    dp[nr][nc] = new_cost
                    heappush(pq, (new_cost, nr, nc, special))
        
        # Special move (if available)
        if special < 1:  # Assuming we can use at most 1 special move
            for dr, dc in special_dir:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < m:
                    new_cost = cost + grid[nr][nc]
                    heappush(pq, (new_cost, nr, nc, special + 1))
    
    return dp[n - 1][m - 1]

if __name__ == "__main__":
    n, m = map(int, input().split())
    grid = []
    for _ in range(n):
        row = list(map(int, input().split()))
        grid.append(row)
    
    result = solve_minimum_path(n, m, grid)
    print(result)


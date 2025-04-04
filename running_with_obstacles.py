def solve_obstacles(n, m, s, e, obstacles):
    """
    Find minimum path to avoid obstacles while running.
    Uses dynamic programming with state tracking.
    """
    INF = 10**9
    obstacles_set = set(obstacles)
    
    # DP: minimum steps to reach position (x, y)
    dp = {}
    
    def dfs(x, y, steps):
        if (x, y) == (s, e):
            return steps
        
        if (x, y) in dp:
            return dp[(x, y)]
        
        if (x, y) in obstacles_set:
            return INF
        
        dp[(x, y)] = INF
        
        # Try all possible moves
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        min_steps = INF
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < m:
                min_steps = min(min_steps, dfs(nx, ny, steps + 1))
        
        dp[(x, y)] = min_steps
        return min_steps
    
    result = dfs(0, 0, 0)
    return result if result < INF else -1

if __name__ == "__main__":
    n, m = map(int, input().split())
    s, e = map(int, input().split())
    k = int(input())
    obstacles = []
    for _ in range(k):
        x, y = map(int, input().split())
        obstacles.append((x, y))
    
    result = solve_obstacles(n, m, s, e, obstacles)
    print(result)


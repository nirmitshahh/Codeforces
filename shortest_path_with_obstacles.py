def solve_shortest_path_with_obstacles(n, m, grid, k, obstacles):
    """
    Find shortest path avoiding dynamic obstacles.
    Uses BFS with time-state tracking.
    """
    from collections import deque
    
    # Track obstacle positions at each time
    obstacle_times = {}
    for t, r, c in obstacles:
        if t not in obstacle_times:
            obstacle_times[t] = set()
        obstacle_times[t].add((r, c))
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0), (0, 0)]  # including wait
    
    # BFS: (row, col, time)
    queue = deque([(0, 0, 0)])
    visited = set([(0, 0, 0)])
    
    while queue:
        r, c, time = queue.popleft()
        
        if r == n - 1 and c == m - 1:
            return time
        
        next_time = time + 1
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            if not (0 <= nr < n and 0 <= nc < m):
                continue
            
            if grid[nr][nc] == '#':
                continue
            
            # Check if obstacle at next position and time
            if next_time in obstacle_times and (nr, nc) in obstacle_times[next_time]:
                continue
            
            state = (nr, nc, next_time)
            if state not in visited:
                visited.add(state)
                queue.append(state)
    
    return -1

if __name__ == "__main__":
    n, m = map(int, input().split())
    grid = [input().strip() for _ in range(n)]
    k = int(input())
    obstacles = []
    for _ in range(k):
        t, r, c = map(int, input().split())
        obstacles.append((t, r - 1, c - 1))
    
    result = solve_shortest_path_with_obstacles(n, m, grid, k, obstacles)
    print(result)


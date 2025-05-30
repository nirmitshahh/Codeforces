def solve_flower_boy(n, m, grid):
    """
    Maximize flower collection by navigating grid with obstacles.
    Uses dynamic programming with state optimization.
    """
    # DP[i][j][dir] = maximum flowers collected at (i,j) coming from direction dir
    # Directions: 0=down, 1=right, 2=up, 3=left
    INF = -10**9
    
    dp = [[[INF] * 4 for _ in range(m)] for _ in range(n)]
    
    # Initialize starting position
    if grid[0][0] != '#':
        flowers = 1 if grid[0][0] == 'F' else 0
        for dir in range(4):
            dp[0][0][dir] = flowers
    
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    max_flowers = 0
    
    for i in range(n):
        for j in range(m):
            if grid[i][j] == '#':
                continue
            
            current_flowers = 1 if grid[i][j] == 'F' else 0
            
            for dir in range(4):
                if dp[i][j][dir] == INF:
                    continue
                
                # Can continue in same direction
                di, dj = directions[dir]
                ni, nj = i + di, j + dj
                if 0 <= ni < n and 0 <= nj < m and grid[ni][nj] != '#':
                    dp[ni][nj][dir] = max(dp[ni][nj][dir], dp[i][j][dir] + (1 if grid[ni][nj] == 'F' else 0))
                
                # Can turn 90 degrees
                for turn in [1, -1]:
                    new_dir = (dir + turn) % 4
                    di, dj = directions[new_dir]
                    ni, nj = i + di, j + dj
                    if 0 <= ni < n and 0 <= nj < m and grid[ni][nj] != '#':
                        dp[ni][nj][new_dir] = max(dp[ni][nj][new_dir], dp[i][j][dir] + (1 if grid[ni][nj] == 'F' else 0))
                
                max_flowers = max(max_flowers, dp[i][j][dir])
    
    return max_flowers

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    m = int(data[1])
    idx = 2
    grid = []
    for i in range(n):
        row = data[idx]
        idx += 1
        grid.append(row)
    
    result = solve_flower_boy(n, m, grid)
    print(result)


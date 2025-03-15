def can_paint_pipes(n, upper_row, lower_row):
    """
    Check if pipes can be painted by navigating through the grid.
    Uses dynamic programming approach to track valid paths.
    """
    # DP table: dp[i][j] = can reach position (i, j)
    # i = 0 for upper row, i = 1 for lower row
    dp = [[False] * n for _ in range(2)]
    
    # Start from upper left
    dp[0][0] = True
    
    for j in range(n):
        for i in range(2):
            if not dp[i][j]:
                continue
            
            current_cell = upper_row[j] if i == 0 else lower_row[j]
            
            # Move right in same row
            if j + 1 < n:
                next_cell = upper_row[j + 1] if i == 0 else lower_row[j + 1]
                if current_cell in ['1', '3', '4', '6'] and next_cell in ['1', '3', '5', '7']:
                    dp[i][j + 1] = True
            
            # Switch rows (only if both cells allow vertical connection)
            other_row = 1 - i
            other_cell = upper_row[j] if other_row == 0 else lower_row[j]
            if current_cell in ['2', '3', '5', '6'] and other_cell in ['2', '3', '4', '5']:
                if j + 1 < n:
                    next_other = upper_row[j + 1] if other_row == 0 else lower_row[j + 1]
                    if next_other in ['1', '3', '5', '7']:
                        dp[other_row][j + 1] = True
    
    return dp[1][n - 1]

if __name__ == "__main__":
    q = int(input())
    for _ in range(q):
        n = int(input())
        upper_row = input().strip()
        lower_row = input().strip()
        result = can_paint_pipes(n, upper_row, lower_row)
        print("YES" if result else "NO")


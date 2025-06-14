def solve_multisets(n, arr):
    """
    Partition array into two multisets with equal sums.
    Uses dynamic programming with subset sum optimization.
    """
    total_sum = sum(arr)
    
    if total_sum % 2 != 0:
        return "NO"
    
    target = total_sum // 2
    
    # DP: can we form sum j using first i elements
    dp = [False] * (target + 1)
    dp[0] = True
    
    for num in arr:
        # Process backwards to avoid using same element twice
        for j in range(target, num - 1, -1):
            if dp[j - num]:
                dp[j] = True
    
    return "YES" if dp[target] else "NO"

if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    result = solve_multisets(n, arr)
    print(result)


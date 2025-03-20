def maximize_expression(n, p, q, r, arr):
    """
    Maximize p*ai + q*aj + r*ak where i <= j <= k.
    Uses dynamic programming with three stages.
    """
    # dp1[i] = maximum of p*arr[j] for j <= i
    dp1 = [float('-inf')] * n
    dp1[0] = p * arr[0]
    for i in range(1, n):
        dp1[i] = max(dp1[i - 1], p * arr[i])
    
    # dp2[i] = maximum of p*arr[j] + q*arr[k] for j <= k <= i
    dp2 = [float('-inf')] * n
    dp2[0] = dp1[0] + q * arr[0]
    for i in range(1, n):
        dp2[i] = max(dp2[i - 1], dp1[i] + q * arr[i])
    
    # dp3[i] = maximum of p*arr[j] + q*arr[k] + r*arr[l] for j <= k <= l <= i
    dp3 = [float('-inf')] * n
    dp3[0] = dp2[0] + r * arr[0]
    for i in range(1, n):
        dp3[i] = max(dp3[i - 1], dp2[i] + r * arr[i])
    
    return dp3[n - 1]

if __name__ == "__main__":
    n, p, q, r = map(int, input().split())
    arr = list(map(int, input().split()))
    result = maximize_expression(n, p, q, r, arr)
    print(result)


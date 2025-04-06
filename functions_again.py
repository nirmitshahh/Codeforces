def solve_functions_again(n, arr):
    """
    Find maximum value of function with alternating signs.
    Uses dynamic programming with two states.
    """
    if n == 1:
        return 0
    
    # Create difference array
    diff = [abs(arr[i] - arr[i + 1]) for i in range(n - 1)]
    
    # DP: max sum ending at position i with positive/negative sign
    dp_pos = [0] * (n - 1)
    dp_neg = [0] * (n - 1)
    
    dp_pos[0] = diff[0]
    dp_neg[0] = -diff[0]
    
    max_val = max(dp_pos[0], dp_neg[0])
    
    for i in range(1, n - 1):
        # Current element should have opposite sign of previous
        dp_pos[i] = max(diff[i], dp_neg[i - 1] + diff[i])
        dp_neg[i] = max(-diff[i], dp_pos[i - 1] - diff[i])
        
        max_val = max(max_val, dp_pos[i], dp_neg[i])
    
    return max_val

if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    result = solve_functions_again(n, arr)
    print(result)


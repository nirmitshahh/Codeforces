def solve_maximum_subarray_sum_ii(n, a, b, arr):
    """
    Find maximum sum of subarray with length between a and b.
    Uses sliding window with deque for efficient range minimum.
    """
    from collections import deque
    
    # Prefix sums
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + arr[i]
    
    # We want to maximize: prefix[r+1] - prefix[l] where b >= r-l+1 >= a
    # This is equivalent to: for each r, minimize prefix[l] where r-b <= l <= r-a
    
    max_sum = float('-inf')
    dq = deque()  # Store indices with increasing prefix values
    
    # Process each possible ending position
    for r in range(a - 1, n):
        # Remove indices that are too far left
        while dq and dq[0] < r - b:
            dq.popleft()
        
        # Add current left boundary (r - a + 1)
        left_idx = r - a + 1
        while dq and prefix[dq[-1]] >= prefix[left_idx]:
            dq.pop()
        dq.append(left_idx)
        
        # Calculate maximum sum ending at r
        if dq:
            min_prefix = prefix[dq[0]]
            current_sum = prefix[r + 1] - min_prefix
            max_sum = max(max_sum, current_sum)
    
    return max_sum

if __name__ == "__main__":
    n, a, b = map(int, input().split())
    arr = list(map(int, input().split()))
    result = solve_maximum_subarray_sum_ii(n, a, b, arr)
    print(result)


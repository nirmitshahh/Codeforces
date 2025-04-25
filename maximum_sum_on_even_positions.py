def solve_maximum_sum(n, arr):
    """
    Find maximum sum on even positions after reversing one subarray.
    Uses dynamic programming to track best reversal.
    """
    # Calculate base sum (even positions)
    base_sum = sum(arr[i] for i in range(0, n, 2))
    
    if n <= 1:
        return base_sum
    
    max_gain = 0
    
    # Try reversing subarrays starting at even positions
    # Pattern: even->odd swap gains (odd[i] - even[i])
    gains = []
    for i in range(0, n - 1, 2):
        gains.append(arr[i + 1] - arr[i])
    
    # Find maximum subarray sum (Kadane's algorithm)
    current = 0
    best = 0
    for gain in gains:
        current = max(0, current + gain)
        best = max(best, current)
    
    max_gain = max(max_gain, best)
    
    # Try reversing subarrays starting at odd positions
    # Pattern: odd->even swap gains (even[i] - odd[i])
    if n > 2:
        gains2 = []
        for i in range(1, n - 1, 2):
            gains2.append(arr[i] - arr[i + 1])
        
        current = 0
        best = 0
        for gain in gains2:
            current = max(0, current + gain)
            best = max(best, current)
        
        max_gain = max(max_gain, best)
    
    return base_sum + max_gain

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    t = int(data[0])
    idx = 1
    
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        arr = list(map(int, data[idx:idx + n]))
        idx += n
        result = solve_maximum_sum(n, arr)
        print(result)


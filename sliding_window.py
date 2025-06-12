def solve_sliding_window(n, k, arr):
    """
    Find maximum sum of k consecutive elements using sliding window.
    Uses efficient window maintenance.
    """
    if k > n:
        return 0
    
    # Calculate initial window sum
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    # Slide the window
    for i in range(k, n):
        window_sum = window_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum

def solve_multiple_queries(n, arr, queries):
    """
    Handle multiple sliding window queries efficiently.
    """
    results = []
    for k in queries:
        result = solve_sliding_window(n, k, arr)
        results.append(result)
    return results

if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    q = int(input())
    queries = [int(input()) for _ in range(q)]
    
    results = solve_multiple_queries(n, arr, queries)
    for result in results:
        print(result)


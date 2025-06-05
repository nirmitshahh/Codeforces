def solve_binary_search_problem(n, arr, queries):
    """
    Process binary search queries and find final position.
    Uses simulation with optimization.
    """
    results = []
    
    for query in queries:
        x = query
        left, right = 0, n - 1
        position = -1
        
        while left <= right:
            mid = (left + right) // 2
            
            if arr[mid] == x:
                position = mid
                break
            elif arr[mid] < x:
                left = mid + 1
            else:
                right = mid - 1
        
        if position == -1:
            # Element not found, determine insertion point
            results.append(left)
        else:
            results.append(position)
    
    return results

if __name__ == "__main__":
    n, q = map(int, input().split())
    arr = list(map(int, input().split()))
    queries = [int(input()) for _ in range(q)]
    
    results = solve_binary_search_problem(n, arr, queries)
    for result in results:
        print(result)


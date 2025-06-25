def solve_three_sequences(n, a, q, queries):
    """
    Maintain three sequences and answer range queries efficiently.
    Uses segment tree or Fenwick tree for range updates.
    """
    # Simplified version using prefix sums and difference arrays
    diff = [a[0]]
    for i in range(1, n):
        diff.append(a[i] - a[i - 1])
    
    results = []
    
    for query in queries:
        if query[0] == 1:
            l, r, x = query[1] - 1, query[2] - 1, query[3]
            # Update difference array
            diff[l] += x
            if r + 1 < n:
                diff[r + 1] -= x
        else:
            # Query: find maximum in range
            l, r = query[1] - 1, query[2] - 1
            
            # Reconstruct values from differences
            current = a[0]
            max_val = current
            for i in range(1, r + 1):
                current += diff[i]
                if i >= l:
                    max_val = max(max_val, current)
            
            results.append(max_val)
    
    return results

if __name__ == "__main__":
    n = int(input())
    a = list(map(int, input().split()))
    q = int(input())
    queries = []
    for _ in range(q):
        query = list(map(int, input().split()))
        queries.append(query)
    
    results = solve_three_sequences(n, a, q, queries)
    for result in results:
        print(result)


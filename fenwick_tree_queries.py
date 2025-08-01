def solve_fenwick_tree_queries(n, arr, queries):
    """
    Handle point update and range sum queries using Fenwick Tree.
    Efficient O(log n) updates and queries.
    """
    class FenwickTree:
        def __init__(self, size):
            self.n = size
            self.tree = [0] * (size + 1)
        
        def update(self, idx, delta):
            while idx <= self.n:
                self.tree[idx] += delta
                idx += idx & -idx
        
        def query(self, idx):
            result = 0
            while idx > 0:
                result += self.tree[idx]
                idx -= idx & -idx
            return result
        
        def range_query(self, l, r):
            return self.query(r) - self.query(l - 1)
    
    ft = FenwickTree(n)
    
    # Initialize Fenwick tree
    for i in range(n):
        ft.update(i + 1, arr[i])
    
    results = []
    
    for query in queries:
        if query[0] == 1:  # Update
            idx, new_val = query[1], query[2]
            old_val = arr[idx - 1]
            delta = new_val - old_val
            arr[idx - 1] = new_val
            ft.update(idx, delta)
        else:  # Range query
            l, r = query[1], query[2]
            result = ft.range_query(l, r)
            results.append(result)
    
    return results

if __name__ == "__main__":
    n, q = map(int, input().split())
    arr = list(map(int, input().split()))
    queries = []
    for _ in range(q):
        query = list(map(int, input().split()))
        queries.append(query)
    
    results = solve_fenwick_tree_queries(n, arr, queries)
    for result in results:
        print(result)


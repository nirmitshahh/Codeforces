def solve_segment_tree_queries(n, arr, queries):
    """
    Handle range update and range query operations efficiently.
    Uses lazy propagation segment tree.
    """
    class SegmentTree:
        def __init__(self, arr):
            self.n = len(arr)
            self.size = 1
            while self.size < self.n:
                self.size *= 2
            self.data = [0] * (2 * self.size)
            self.lazy = [0] * (2 * self.size)
            
            # Build tree
            for i in range(self.n):
                self.data[self.size + i] = arr[i]
            for i in range(self.size - 1, 0, -1):
                self.data[i] = self.data[2 * i] + self.data[2 * i + 1]
        
        def push(self, idx, l, r):
            if self.lazy[idx] != 0:
                self.data[idx] += self.lazy[idx] * (r - l + 1)
                if l != r:
                    self.lazy[2 * idx] += self.lazy[idx]
                    self.lazy[2 * idx + 1] += self.lazy[idx]
                self.lazy[idx] = 0
        
        def update_range(self, l, r, val, idx=1, seg_l=0, seg_r=None):
            if seg_r is None:
                seg_r = self.size - 1
            
            self.push(idx, seg_l, seg_r)
            
            if r < seg_l or l > seg_r:
                return
            
            if l <= seg_l and seg_r <= r:
                self.lazy[idx] += val
                self.push(idx, seg_l, seg_r)
                return
            
            mid = (seg_l + seg_r) // 2
            self.update_range(l, r, val, 2 * idx, seg_l, mid)
            self.update_range(l, r, val, 2 * idx + 1, mid + 1, seg_r)
            self.data[idx] = self.data[2 * idx] + self.data[2 * idx + 1]
        
        def query_range(self, l, r, idx=1, seg_l=0, seg_r=None):
            if seg_r is None:
                seg_r = self.size - 1
            
            self.push(idx, seg_l, seg_r)
            
            if r < seg_l or l > seg_r:
                return 0
            
            if l <= seg_l and seg_r <= r:
                return self.data[idx]
            
            mid = (seg_l + seg_r) // 2
            left_sum = self.query_range(l, r, 2 * idx, seg_l, mid)
            right_sum = self.query_range(l, r, 2 * idx + 1, mid + 1, seg_r)
            return left_sum + right_sum
    
    tree = SegmentTree(arr)
    results = []
    
    for query in queries:
        if query[0] == 1:  # Update
            l, r, val = query[1] - 1, query[2] - 1, query[3]
            tree.update_range(l, r, val)
        else:  # Query
            l, r = query[1] - 1, query[2] - 1
            result = tree.query_range(l, r)
            results.append(result)
    
    return results

if __name__ == "__main__":
    n, q = map(int, input().split())
    arr = list(map(int, input().split()))
    queries = []
    for _ in range(q):
        query = list(map(int, input().split()))
        queries.append(query)
    
    results = solve_segment_tree_queries(n, arr, queries)
    for result in results:
        print(result)


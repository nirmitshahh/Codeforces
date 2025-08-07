def solve_suffix_array_queries(s, queries):
    """
    Handle string queries using suffix array and LCP array.
    Supports substring matching and longest common prefix queries.
    """
    n = len(s)
    
    # Build suffix array
    suffixes = []
    for i in range(n):
        suffixes.append((s[i:], i))
    suffixes.sort()
    
    suffix_array = [idx for _, idx in suffixes]
    
    # Build inverse suffix array
    rank = [0] * n
    for i in range(n):
        rank[suffix_array[i]] = i
    
    # Build LCP array using Kasai's algorithm
    lcp = [0] * n
    k = 0
    for i in range(n):
        if rank[i] == n - 1:
            k = 0
            continue
        
        j = suffix_array[rank[i] + 1]
        while i + k < n and j + k < n and s[i + k] == s[j + k]:
            k += 1
        lcp[rank[i]] = k
        if k > 0:
            k -= 1
    
    # Preprocess for range minimum query on LCP
    LOG = 20
    st = [[0] * n for _ in range(LOG)]
    st[0] = lcp[:]
    
    for i in range(1, LOG):
        for j in range(n - (1 << i) + 1):
            st[i][j] = min(st[i - 1][j], st[i - 1][j + (1 << (i - 1))])
    
    def lcp_query(l, r):
        if l == r:
            return n - suffix_array[l]
        l += 1
        length = r - l + 1
        k = length.bit_length() - 1
        return min(st[k][l], st[k][r - (1 << k) + 1])
    
    results = []
    for query in queries:
        if query[0] == 1:  # Count occurrences of substring
            pattern = query[1]
            # Binary search for leftmost and rightmost occurrence
            left = 0
            right = n - 1
            
            # Find left boundary
            left_bound = n
            lo, hi = 0, n - 1
            while lo <= hi:
                mid = (lo + hi) // 2
                suffix_idx = suffix_array[mid]
                suffix_str = s[suffix_idx:suffix_idx + len(pattern)]
                
                if suffix_str >= pattern:
                    left_bound = mid
                    hi = mid - 1
                else:
                    lo = mid + 1
            
            # Find right boundary
            right_bound = -1
            lo, hi = 0, n - 1
            while lo <= hi:
                mid = (lo + hi) // 2
                suffix_idx = suffix_array[mid]
                suffix_str = s[suffix_idx:suffix_idx + len(pattern)]
                
                if suffix_str <= pattern:
                    right_bound = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            
            count = max(0, right_bound - left_bound + 1) if right_bound >= left_bound else 0
            results.append(count)
        else:  # Longest common prefix of two suffixes
            i, j = query[1], query[2]
            r1, r2 = rank[i], rank[j]
            if r1 > r2:
                r1, r2 = r2, r1
            lcp_len = lcp_query(r1, r2)
            results.append(lcp_len)
    
    return results

if __name__ == "__main__":
    s = input().strip()
    q = int(input())
    queries = []
    for _ in range(q):
        parts = input().split()
        if parts[0] == '1':
            queries.append((1, parts[1]))
        else:
            queries.append((2, int(parts[1]), int(parts[2])))
    
    results = solve_suffix_array_queries(s, queries)
    for result in results:
        print(result)


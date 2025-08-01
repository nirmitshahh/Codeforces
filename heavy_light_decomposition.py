def solve_heavy_light_decomposition(n, edges, queries):
    """
    Handle path queries on tree using Heavy-Light Decomposition.
    Supports path sum and path update operations.
    """
    from collections import defaultdict
    
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    
    # Build tree structure
    parent = [0] * (n + 1)
    depth = [0] * (n + 1)
    size = [0] * (n + 1)
    heavy = [0] * (n + 1)
    head = [0] * (n + 1)
    pos = [0] * (n + 1)
    values = [0] * (n + 1)
    
    def dfs1(u, p, d):
        parent[u] = p
        depth[u] = d
        size[u] = 1
        max_size = 0
        
        for v, w in graph[u]:
            if v != p:
                values[v] = w
                child_size = dfs1(v, u, d + 1)
                size[u] += child_size
                if child_size > max_size:
                    max_size = child_size
                    heavy[u] = v
        
        return size[u]
    
    dfs1(1, 0, 0)
    
    curr_pos = 1
    
    def dfs2(u, h):
        nonlocal curr_pos
        head[u] = h
        pos[u] = curr_pos
        curr_pos += 1
        
        if heavy[u]:
            dfs2(heavy[u], h)
        
        for v, w in graph[u]:
            if v != parent[u] and v != heavy[u]:
                dfs2(v, v)
    
    dfs2(1, 1)
    
    # Build segment tree for path queries
    seg_tree = [0] * (4 * n)
    
    def update_seg_tree(idx, val, node=1, l=1, r=n):
        if l == r:
            seg_tree[node] = val
            return
        mid = (l + r) // 2
        if idx <= mid:
            update_seg_tree(idx, val, 2 * node, l, mid)
        else:
            update_seg_tree(idx, val, 2 * node + 1, mid + 1, r)
        seg_tree[node] = seg_tree[2 * node] + seg_tree[2 * node + 1]
    
    def query_seg_tree(ql, qr, node=1, l=1, r=n):
        if qr < l or ql > r:
            return 0
        if ql <= l and r <= qr:
            return seg_tree[node]
        mid = (l + r) // 2
        return query_seg_tree(ql, qr, 2 * node, l, mid) + query_seg_tree(ql, qr, 2 * node + 1, mid + 1, r)
    
    # Initialize segment tree
    for i in range(1, n + 1):
        update_seg_tree(pos[i], values[i])
    
    def path_query(u, v):
        result = 0
        while head[u] != head[v]:
            if depth[head[u]] < depth[head[v]]:
                u, v = v, u
            result += query_seg_tree(pos[head[u]], pos[u])
            u = parent[head[u]]
        
        if depth[u] > depth[v]:
            u, v = v, u
        result += query_seg_tree(pos[u] + 1, pos[v])
        return result
    
    results = []
    for query in queries:
        if query[0] == 1:  # Path query
            u, v = query[1], query[2]
            result = path_query(u, v)
            results.append(result)
        else:  # Update edge
            edge_idx, new_w = query[1], query[2]
            u, v, _ = edges[edge_idx - 1]
            if parent[u] == v:
                update_seg_tree(pos[u], new_w)
            else:
                update_seg_tree(pos[v], new_w)
    
    return results

if __name__ == "__main__":
    n = int(input())
    edges = []
    for _ in range(n - 1):
        u, v, w = map(int, input().split())
        edges.append((u, v, w))
    
    q = int(input())
    queries = []
    for _ in range(q):
        query = list(map(int, input().split()))
        queries.append(query)
    
    results = solve_heavy_light_decomposition(n, edges, queries)
    for result in results:
        print(result)


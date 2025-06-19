def solve_kefa_and_park(n, m, has_cat, edges):
    """
    Count paths from root to leaf with at most m consecutive cats.
    Uses DFS with constraint tracking.
    """
    from collections import defaultdict
    
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    
    count = 0
    
    def dfs(node, parent, consecutive_cats):
        nonlocal count
        
        if has_cat[node]:
            consecutive_cats += 1
        else:
            consecutive_cats = 0
        
        if consecutive_cats > m:
            return
        
        # Check if leaf node
        is_leaf = True
        for neighbor in graph[node]:
            if neighbor != parent:
                is_leaf = False
                dfs(neighbor, node, consecutive_cats)
        
        if is_leaf:
            count += 1
    
    dfs(1, -1, 0)
    return count

if __name__ == "__main__":
    n, m = map(int, input().split())
    has_cat = [0] * (n + 1)
    cat_list = list(map(int, input().split()))
    for i in range(1, n + 1):
        has_cat[i] = cat_list[i - 1]
    
    edges = []
    for _ in range(n - 1):
        u, v = map(int, input().split())
        edges.append((u, v))
    
    result = solve_kefa_and_park(n, m, has_cat, edges)
    print(result)


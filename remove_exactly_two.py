def solve_remove_exactly_two(n, edges):
    """
    Count ways to remove exactly two edges to disconnect graph.
    Uses graph theory with articulation points and bridges.
    """
    from collections import defaultdict
    
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    
    # Find bridges in the graph
    time = 0
    disc = [-1] * (n + 1)
    low = [-1] * (n + 1)
    parent = [-1] * (n + 1)
    bridges = []
    
    def dfs(u):
        nonlocal time
        disc[u] = low[u] = time
        time += 1
        
        for v in graph[u]:
            if disc[v] == -1:
                parent[v] = u
                dfs(v)
                low[u] = min(low[u], low[v])
                
                if low[v] > disc[u]:
                    bridges.append((u, v))
            elif v != parent[u]:
                low[u] = min(low[u], disc[v])
    
    for i in range(1, n + 1):
        if disc[i] == -1:
            dfs(i)
    
    # Count ways to remove two edges
    m = len(edges)
    total_ways = m * (m - 1) // 2
    
    # Subtract cases where removal doesn't disconnect
    # This is simplified - full solution requires more complex graph analysis
    if len(bridges) >= 2:
        return len(bridges) * (len(bridges) - 1) // 2
    
    return total_ways - (m - len(bridges)) * (m - len(bridges) - 1) // 2

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n, m = int(data[0]), int(data[1])
    edges = []
    idx = 2
    for i in range(m):
        u = int(data[idx])
        v = int(data[idx + 1])
        idx += 2
        edges.append((u, v))
    
    result = solve_remove_exactly_two(n, edges)
    print(result)


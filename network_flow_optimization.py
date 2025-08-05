def solve_network_flow(n, m, source, sink, edges):
    """
    Find maximum flow in network using Edmonds-Karp algorithm.
    Handles capacity constraints on edges.
    """
    from collections import defaultdict, deque
    
    graph = defaultdict(dict)
    for u, v, cap in edges:
        if v not in graph[u]:
            graph[u][v] = 0
        if u not in graph[v]:
            graph[v][u] = 0
        graph[u][v] += cap
    
    def bfs():
        parent = {}
        visited = set()
        queue = deque([source])
        visited.add(source)
        parent[source] = None
        
        while queue:
            u = queue.popleft()
            
            if u == sink:
                path = []
                v = sink
                while v is not None:
                    path.append(v)
                    v = parent[v]
                return path[::-1]
            
            for v, cap in graph[u].items():
                if v not in visited and cap > 0:
                    visited.add(v)
                    parent[v] = u
                    queue.append(v)
        
        return None
    
    max_flow = 0
    
    while True:
        path = bfs()
        if path is None:
            break
        
        # Find minimum capacity along path
        min_cap = float('inf')
        for i in range(len(path) - 1):
            u, v = path[i], path[i + 1]
            min_cap = min(min_cap, graph[u][v])
        
        # Update residual graph
        for i in range(len(path) - 1):
            u, v = path[i], path[i + 1]
            graph[u][v] -= min_cap
            graph[v][u] += min_cap
        
        max_flow += min_cap
    
    return max_flow

if __name__ == "__main__":
    n, m = map(int, input().split())
    source, sink = map(int, input().split())
    edges = []
    for _ in range(m):
        u, v, cap = map(int, input().split())
        edges.append((u, v, cap))
    
    result = solve_network_flow(n, m, source, sink, edges)
    print(result)


def solve_topological_sort(n, m, edges):
    """
    Perform topological sort on directed acyclic graph.
    Uses Kahn's algorithm with in-degree tracking.
    """
    from collections import defaultdict, deque
    
    graph = defaultdict(list)
    in_degree = [0] * (n + 1)
    
    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1
    
    # Find all nodes with zero in-degree
    queue = deque()
    for i in range(1, n + 1):
        if in_degree[i] == 0:
            queue.append(i)
    
    result = []
    
    while queue:
        u = queue.popleft()
        result.append(u)
        
        for v in graph[u]:
            in_degree[v] -= 1
            if in_degree[v] == 0:
                queue.append(v)
    
    if len(result) != n:
        return []  # Cycle exists
    
    return result

if __name__ == "__main__":
    n, m = map(int, input().split())
    edges = []
    for _ in range(m):
        u, v = map(int, input().split())
        edges.append((u, v))
    
    result = solve_topological_sort(n, m, edges)
    if result:
        print(' '.join(map(str, result)))
    else:
        print(-1)


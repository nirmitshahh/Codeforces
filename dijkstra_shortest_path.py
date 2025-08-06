def solve_dijkstra_shortest_path(n, m, source, edges):
    """
    Find shortest paths from source to all vertices using Dijkstra's algorithm.
    Uses priority queue for efficient implementation.
    """
    from collections import defaultdict
    from heapq import heappush, heappop
    import sys
    
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    
    INF = 10**18
    dist = [INF] * (n + 1)
    dist[source] = 0
    visited = [False] * (n + 1)
    
    pq = [(0, source)]
    
    while pq:
        d, u = heappop(pq)
        
        if visited[u]:
            continue
        
        visited[u] = True
        
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heappush(pq, (dist[v], v))
    
    return dist[1:]

if __name__ == "__main__":
    n, m = map(int, input().split())
    source = int(input())
    edges = []
    for _ in range(m):
        u, v, w = map(int, input().split())
        edges.append((u, v, w))
    
    distances = solve_dijkstra_shortest_path(n, m, source, edges)
    for d in distances:
        print(d if d < 10**18 else -1)


import sys

def dijkstra(graph,src):
    v = len(graph)

    dist = [sys.maxsize]*v
    visited  = [False]*v
    dist[src]=0

    for i in range(v):
        min = sys.maxsize
        u = -1
        for j in range(v):
            if not visited[i] and dist[i]<min:
                min  = dist[i]
                u = i
        visited[u]=True
        for v in range(v):
            if graph[u][v]!=0 and not visited[v]:
                if dist[v]>dist[u]+graph[u][v]:
                    dist[v]=dist[u]+graph[u][v]
    
    return dist


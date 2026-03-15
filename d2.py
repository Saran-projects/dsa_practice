import sys

def d2(graph,src):
    v = len(graph)
    dist = [sys.maxsize]*v
    visit = [False]*v
    for i in range(v):
        min = sys.maxsize
        u = -1
        for j in range(v):
            if not visit[j] and dist[i]<min:
                min = dist[i]
                u = i
        visit[u] = True
        for k in range(v):
            if not visit[k] and graph[u][k]+dist[u]<dist[k]:
                dist[k] = graph[u][k]+dist[u]
    
    return dist


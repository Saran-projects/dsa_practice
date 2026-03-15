class graph:
    def __init__(self,v):
        self.v =v
        self.adj = [[] for _ in range(v)]
    
    def addedge(self,u,v):
        self.adj[u].append(v)
        self.adj[v].append(u)

    def dfs(self,start,visited = None):
        if visited == None:
            visited = [False]*self.v
        print(start,end=" ")
        visited[start]=True
        for i in self.adj[start]:
            if not visited[i]:
                self.dfs(i,visited)
    
    def bfs(self,start):
        from collections import deque
        visited = [False]*self.v
        q = deque()
        q.append(start)
        visited[start]=True
        while q:
            node = q.popleft()
            print(node,end=" ")
            for i in self.adj[node]:
                if visited[i]==False:
                    q.append(i)
                    visited[i]=True

    def cycle(self,start):
        visted={}
        for v in self.adj[start]:
            edge = (min(v,start),max(v,start))

            if edge in visted:
                return "cycle exists"
            
            visted.add(edge)
            self.cycle(v)
        return False
    

    






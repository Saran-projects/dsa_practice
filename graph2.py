class graph:
    def __init__(self,value):
        self.v = value
        self.mat = [[0]*self.v for i in range(self.v)]

    def addedge(self,u,v):
        self.mat[u][v]=1
        self.mat[v][u]=1
    
    def dfs(self,start,visited= None):
        if visited == None:
            visited = [False]*self.v
        visited[start]=True
        print(start,end=" ")
        for i in range(self.v):
            if not visited[i] and self.mat[start][i]==1:
                self.dfs(i,visited)

    def bfs(self,start):
        from collections import deque
        q = deque()
        visited = [False]*self.v
        q.append(start)
        visited[start]=True
        while q:
            curr=q.popleft()
            print(curr,end=" ")
            for i in range(self.v):
                if not visited[i] and self.mat[curr][i]==1:
                    q.append(i)
                    visited[i]=True

   
                    









        
        
    

        
       

def dfs(r,c,R,C,visited,matrix):
    if r<0 or c<0 or r>=R or c>=C:
        return
    if visited[r][c] or matrix[r][c]==0:
        return
    visited[r][c]=True
    for dr,dc in [(1,0),(0,1),(-1,0),(0,-1)]:
        dfs(r+dr,c+dc,R,C,visited,matrix)

R,C = map(int,input().split())
mat=[]
for r in range(R):
    row = list[map(int,input().split())]
    mat.append(row)

visit = [[False]*C for r in range(R)]
count = 0
for i in range(R):
    for j in range(C):
        if not visit[i][j] and mat[i][j]==1:
            dfs(i,j,R,C,visit,mat)
            count+=1
print(count)



def abc(n,k):
    a = {i for i in range(1,n+1)}
    a1 = 1
    a.discard(a1)
    while True:
        a1 = (a1+k)%n
        if a1 ==1:
            break
        if a == 0:
            a.discard(n)
            continue
        a.discard(a1)
    
    if len(a)<1:
        return 0
    else:
        arr = [i for i in a]
        return " ".join(str(arr))
    
def gri(grid,m,n):

    
    def dfs(r,c):
        grid[r][c]=0
        c2 = 1
        for nr,nc in [(r-1,c),(r+1,c),(r,c+1),(r,c-1)]:
            if 0<=nr<m and 0<=nc<n and grid[nr][nc]==1:
                c2+=dfs(nr,nc)
        return c2
    c1 = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j]==1:
                co = dfs(i,j)
                if co>1:
                    c1+=co
    
    return c1

                


def main():
    print(abc(10,2))
    grid = [[1,1,0,0],[1,0,0,0],[0,0,0,1],[1,0,0,0]]
    print(gri(grid,4,4))
main()
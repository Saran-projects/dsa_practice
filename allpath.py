def allpath(r,c,R,C,path,visited,matrix):
    if r == R-1 and c==C-1:
        print(path+"\n")
        return
    if r<0 or c<0 or c>=C or r>=R:
        return 
    if visited[r][c] == True or matrix[r][c]==0:
        return 
    
    visited[r][c] = True

    allpath(r+1,c,R,C,path+"D",visited,matrix)
    allpath(r-1,c,R,C,path+"U",visited,matrix)
    allpath(r,c-1,R,C,path+"L",visited,matrix)
    allpath(r,c+1,R,C,path+"R",visited,matrix)

    visited[r][c]=False

R, C = 3, 3
mat = [
    [1,1,1],
    [1,1,1],
    [1,1,1]
]

visited = [[False]*C for _ in range(R)]

allpath(0,0,R,C,"",visited,mat)
print(visited)

#jijijkjg
#jkdnjknjfnjk
#jndjknjkdfnj

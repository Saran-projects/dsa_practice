def allpath(r,c,R,C,path,visited,matrix):
    if r == R-1 and c == C-1:
        print(path+"\n")
    if r<0 or c<0 or r>=R or c>=C:
        return
    if visited[r][c] or matrix[r][c]==0:
        return
    
    visited[r][c]=True

    allpath(r+1,c,R,C,path+'D',visited,matrix)
    allpath(r-1,c,R,C,path+'U',visited,matrix)
    allpath(r,c+1,R,C,path+'R',visited,matrix)
    allpath(r,c-1,R,C,path+'L',visited,matrix)

    visited[r][c]=False







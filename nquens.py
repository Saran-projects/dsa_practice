def issafe(r,c,n,board):
    for i in range(n):
        if board[i][c] == "Q":
            return False
        
    i = r-1
    j = c-1
    while i>=0 and j>=0:
        if board[i][j] == "Q":
            return False
        i-=1
        j-=1

    i = r-1
    j = c+1
    while i>=0 and j<n:
        if board[i][j] == "Q":
            return False
        i-=1
        j+=1
    return True

def q(r,n,booard):
    if r == n:
        for i in booard:
            print(" ".join(i))
        print()
        return
    
    for col in range(n):
        if issafe(r,col,n,booard):
            booard[r][col]="Q"
            q(r+1,n,booard)
            booard[r][col]="."

n = 4
board = [["."]*n for i in range(n)]
q(0,n,board)

    
        

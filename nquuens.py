def isafe(row,col,board,n):

    for i in range(n):
        if board[i][col]=="Q":
            return False
    
    i,j=row-1,col-1
    while i>=0 and j>=0:
        if board[i][j]=="Q":
            return False
        i-=1
        j-=1
    
    i,j = row-1,col+1
    while i>=0 and j<n:
        if board[i][j]=="Q":
            return False
        i-=1
        j+=1
    return True

def nquenns(row,board,n):
    if row==n:
        for i in board:
            print(" ".join(i))
        print()
        return
    
    for col in range(n):
        if isafe(row,col,board,n):
            board[row][col]="Q"
            nquenns(row+1,board,n)
            board[row][col]="."
n = 90
board = [["."]*n for i in range(n)]
nquenns(0,board,n)
print(board)




   
def isSafe(row,col,board,n):
    for i in range(row):
        if board[i]==col:
            return False
        
    for i in range(row):
        if(abs(board[i]-col)==abs(i-row)):
            return False
    
    return True

def findSolution(board,row,n):
    if(row==n):
        print(board)
        return True
    
    for col in range(n):
        if isSafe(row,col,board,n):
            board[row]=col
            
            if findSolution(board,row+1,n):
                return True
            
            board[row]=-1
            
n=3
board= [-1]*n

findSolution(board,0,n)
class Solution:
    def solve(self, board: List[List[str]]) -> None:
    

        def dfs(i,j):
            if 0<=i<len(board) and 0<=j<len(board[0]) and board[i][j] == "O":
                board[i][j] = "G"
                for a,b in [[i+1,j],[i-1,j],[i,j-1],[i,j+1]]:
                    dfs(a,b)


        for row in [0, len(board)-1]:
            for col in range(len(board[0])):
                if board[row][col] == "O":
                    dfs(row,col)

        for row in range(len(board)):
            for col in [0, len(board[0])-1]:
                if board[row][col] == "O":
                    dfs(row,col)
        
        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] == "O":
                    board[row][col] = "X"
                
                elif board[row][col] == "G":
                    board[row][col] = "O"

                        
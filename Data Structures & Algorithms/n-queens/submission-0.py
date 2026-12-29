class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        def checkQueens(grid, coord):
            nonlocal n
            # Checks if a queen can be placed here
            # Horizontal check:
            for i in grid[coord[0]]:
                if i == "Q":
                    return False
            
            # Vertical check:
            for i in range(n):
                if grid[i][coord[1]] == "Q":
                    return False

            # Diagonals check:
            ## Up left
            i, j = coord
            while 0 <= i < n and 0 <= j < n:
                if grid[i][j] == "Q":
                    return False
                i -= 1
                j -= 1

            ## Up right
            i, j = coord
            while 0 <= i < n and 0 <= j < n:
                if grid[i][j] == "Q":
                    return False
                i += 1
                j -= 1

            ## Down left
            i, j = coord
            while 0 <= i < n and 0 <= j < n:
                if grid[i][j] == "Q":
                    return False
                i -= 1
                j += 1
            
            ## Down right
            i, j = coord
            while 0 <= i < n and 0 <= j < n:
                if grid[i][j] == "Q":
                    return False
                i += 1
                j += 1
            
            return True
        
        def dfs(i, board):
            if i >= n:
                res.append(list(board))
            else:
                for j in range(n):
                    if checkQueens(list(board), (i, j)):
                        newBoard = list(board)
                        newBoard[i] = board[i][0:j] + "Q" + board[i][j+1:]
                        dfs(i + 1, list(newBoard))

        board = ["." * n for _ in range(n)]

        dfs(0, board)
        return res
        


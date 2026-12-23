class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = []
        columns = []
        boxes = [[set() for i in range(3)] for i in range(3)]

        for row in board:
            rows.append(set(row))
        
        for i in range(0, 9):
            column = []
            for row in board:
                column.append(row[i])
            columns.append(set(column))
        
        for i in range(0, 9):
            for j in range(0, 9):
                if board[i][j] != ".":
                    boxes[i // 3][j // 3].add(board[i][j])
        
        for i in range(0, 9):
            for j in range(0, 9):
                num = board[i][j]
                if num != ".":
                    if num not in rows[i] or num not in columns[j] or num not in boxes[i // 3][j // 3]:
                        return False
                    rows[i].remove(num)
                    columns[j].remove(num)
                    boxes[i // 3][j // 3].remove(num)
        
        return True

        
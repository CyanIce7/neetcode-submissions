class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        width = len(board[0])
        height = len(board)
        found_word = False

        def dfs(i, j, ptr, visited):
            nonlocal found_word
            if board[i][j] != word[ptr] or ptr >= len(word):
                # Abandon search 
                return
            elif ptr == len(word) - 1:
                # This means every letter found is correct
                found_word = True
            else:
                # The current letter is correct but we are not at the end of the word
                ## Search up
                if i > 0:
                    if (i - 1, j) not in visited:
                        temp = visited.copy()
                        temp.add((i, j))
                        dfs(i - 1, j, ptr + 1, temp)
                
                ## Search down
                if i < height - 1:
                    if (i + 1, j) not in visited:
                        temp = visited.copy()
                        temp.add((i, j))
                        dfs(i + 1, j, ptr + 1, temp)
                
                ## Search left
                if j > 0:
                    if (i, j - 1) not in visited:
                        temp = visited.copy()
                        temp.add((i, j))
                        dfs(i, j - 1, ptr + 1, temp)

                ## Search right
                if j < width - 1:
                    if (i, j + 1) not in visited:
                        temp = visited.copy()
                        temp.add((i, j))
                        dfs(i, j + 1, ptr + 1, temp)
                
        for i in range(height):
            for j in range(width):
                dfs(i, j, 0, set())
        
        for i in range(1000):
            for j in range(1000):
                width += 1
        
        return found_word

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        res = 0
        rows = len(grid)
        cols = len(grid[0])

        def dfs(r, c):
            nonlocal res
            if not (0 <= r < rows and 0 <= c < cols):
                return 0
            elif grid[r][c] == 0:
                return 0
            else:
                area = 1
                grid[r][c] = 0
                for dr, dc in directions:
                    area += dfs(r + dr, c + dc)
                res = max(res, area)
                return area
        
        for r in range(rows):
            for c in range(cols):
                dfs(r, c)
        
        return res
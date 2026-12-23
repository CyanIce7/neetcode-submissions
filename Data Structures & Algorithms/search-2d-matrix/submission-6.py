class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Find the correct row
        br = 0
        er = len(matrix) - 1

        if target == matrix[br][0] or target == matrix[er][0]:
            return True

        if target < matrix[br][0]:
            return False

        if target > matrix[er][0]:
            br = er
        
        count = 0
        while br < er:
            m = (br + er) // 2
            curr = matrix[m][0]
            if curr == target:
                return True
            elif matrix[br][0] == target:
                return True
            elif matrix[er][0] == target:
                return True
            elif er - br == 1 and matrix[br][0] < target < matrix[er][0]:
                break
            elif target < curr:
                er = m
            elif target > curr:
                br = m
            
        # Find the correct column
        bc = 0
        ec = len(matrix[br]) - 1
        while bc <= ec:
            m = (bc + ec) // 2
            curr = matrix[br][m]
            if curr == target:
                return True
            elif target < curr:
                ec = m - 1
            elif target > curr:
                bc = m + 1

        return False
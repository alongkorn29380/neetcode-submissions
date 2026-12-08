class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS = len(matrix)
        COLS = len(matrix[0])

        L = 0
        R = ROWS * COLS - 1

        while L <= R:
            mid = L + (R - L) // 2
            row, col = mid // COLS, mid % COLS
            if target > matrix[row][col]:
                L = mid + 1
            elif target < matrix[row][col]:
                R = mid - 1
            else:
                return True
        return False

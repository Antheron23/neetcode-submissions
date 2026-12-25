class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])
        rf , cf = [False]*rows, [False]*cols

        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    rf[r] = True
                    cf[c] = True

        for r in range(rows):
            for c in range(cols):
                if rf[r] or cf[c]:
                    matrix[r][c] = 0
        
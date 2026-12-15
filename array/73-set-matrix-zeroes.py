class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows = len(matrix)
        cols = len(matrix[0])
        # find where is 0 first
        # create an additional matrix, fill 0 on that
        # fill 1
        row_marker = [1] * rows
        col_marker = [1] * cols
        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == 0:
                    # fill rows + cols
                    row_marker[i] = 0
                    col_marker[j] = 0
        # change in matrix
        for i in range(rows):
            for j in range(cols):
                if row_marker[i] == 0 or col_marker[j] == 0:
                    matrix[i][j] = 0
        # tc: o(m * n)
        # sc: o(m + n)

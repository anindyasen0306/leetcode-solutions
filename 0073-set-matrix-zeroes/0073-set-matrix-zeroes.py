class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        r = len(matrix)
        c = len(matrix[0])
        rowTracker = [0]*r
        colTracker = [0]*c

        for i in range(0,r):
            for j in range(0,c):
                if matrix[i][j] == 0:
                    rowTracker[i] = -1
                    colTracker[j] = -1

        for i in range(0,r):
            for j in range(0,c):
                if rowTracker[i] == -1 or colTracker[j] == -1:
                    matrix[i][j] = 0
        return matrix
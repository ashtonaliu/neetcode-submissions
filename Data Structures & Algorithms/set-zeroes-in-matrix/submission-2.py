class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])
        new = set()
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0 and (r, c) not in new:
                    for i in range(ROWS):
                        if matrix[i][c] != 0:
                            matrix[i][c] = 0
                            new.add((i, c))
                    for j in range(COLS):
                        if matrix[r][j] != 0:
                            matrix[r][j] = 0
                            new.add((r, j))
        
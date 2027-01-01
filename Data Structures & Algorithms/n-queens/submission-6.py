class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []

        board = [["."] * n for i in range(n)]

        def isSafe(r,c):
            row = r - 1
            while row >= 0:
                if board[row][c] == "Q":
                    return False
                row -= 1
            
            row,col = r-1,c-1

            while row >= 0 and col >= 0:
                if board[row][col] == "Q":
                    return False
                row -= 1
                col -= 1

            row,col = r-1,c+1

            while row >= 0 and col < n:
                if board[row][col] == "Q":
                    return False
                row -= 1
                col += 1
            
            return True

        def bt(r):   
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return

            for c in range(n):
                if isSafe(r,c):
                    board[r][c] = "Q"
                    bt(r+1)
                    board[r][c] = "."
        bt(0)
        return res

     
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS = len(board)
        COL = len(board[0])
        seen = set()

        def dfs(r,c,i):
            if i == len(word):
                return True

            if r < 0 or c < 0 or r >= ROWS or c >= COL or (r,c) in seen  or word[i] != board[r][c] :
                return False
            
            seen.add((r,c))
            ans = dfs(r+1,c,i+1) or dfs(r-1,c,i+1) or dfs(r,c+1,i+1) or dfs(r,c-1,i+1)
            seen.remove((r,c))
            return ans
            



        for r in range(len(board)):
            for c in range(len(board[0])):
                if dfs(r,c,0):
                    return True
        return False

        
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])

        def dfs(r, c, remaining):
            if len(remaining) == 0:
                return True
                
            if r >= rows or r < 0 or c < 0 or c >= cols or board[r][c] != remaining[0]:
                return False

            tmp = board[r][c]
            board[r][c] = '#' # visited
            found = (dfs(r+1,c,str(remaining[1:])) or dfs(r-1,c,str(remaining[1:])) or dfs(r,c+1,str(remaining[1:])) or dfs(r,c-1,str(remaining[1:])))

            board[r][c] = tmp

            return found
            
        
        for i in range(rows):
            for j in range(cols):
                if dfs(i, j, word):
                    return True


        return False

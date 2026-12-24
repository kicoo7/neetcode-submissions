class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        rows = len(grid)
        cols = len(grid[0])

        def dfs(r,c):
            if r >= rows or r < 0 or c < 0 or c>=cols or grid[r][c] != '1':
                return 0

            
            grid[r][c] = '#' #counted

            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1) 


        for i in range(0, rows):
            for j in range(0, cols):
                if grid[i][j] == '1':
                    dfs(i,j)
                    count+=1

        return count
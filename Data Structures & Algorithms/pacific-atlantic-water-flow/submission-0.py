class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        results = []
        rows = len(heights)
        cols = len(heights[0])
        pac, atl = set(), set()


        def dfs(r,c, visited, prev):
            if r < 0 or r >= rows or c < 0 or c >= cols or (r, c) in visited or heights[r][c] < prev:
                return
                
            visited.add((r,c))

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                dfs(r + dr, c + dc, visited, heights[r][c])
                

        for c in range(cols):
            dfs(0,c,pac, heights[0][c])
            dfs(rows-1,c,atl, heights[rows-1][c])

        for r in range(rows):
            dfs(r, 0, pac, heights[r][0])                # left edge → Pacific
            dfs(r, cols - 1, atl, heights[r][cols - 1])  # right edge → Atlantic

        return [[r,c] for r,c in pac & atl]

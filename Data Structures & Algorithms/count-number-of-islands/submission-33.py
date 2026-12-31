class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        numIslands = 0 
        def dfs(r,c):
            if (r < 0 or c < 0 or r == rows or c == cols or grid[r][c] == "0"):
                return
            grid[r][c] = "0"
            for dr, dc in directions:
                dfs(r+dr, c+dc)

        for r in rows:
            for c in cols:
                if grid[r][c] == "1":
                    dfs(r,c)
                    numIslands += 1
        return numIslands
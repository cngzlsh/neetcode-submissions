class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        from functools import cache
        nrows, ncols = len(grid), len(grid[0])

        @cache
        def dfs(i, j):
            # let this be the minimum path sum from (i,j) to bottom right
            if i == nrows or j == ncols:
                return float('inf')
            if i == nrows-1 and j ==ncols-1:
                return grid[i][j]
            
            return grid[i][j] + min(dfs(i+1,j), dfs(i,j+1))
        
        return dfs(0,0)
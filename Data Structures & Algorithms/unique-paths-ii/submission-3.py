class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows, cols = len(obstacleGrid), len(obstacleGrid[0])
        from functools import cache
        @cache
        def dfs(i,j):
            if obstacleGrid[i][j] == 1:
                return 0
            if i == rows - 1 and j == cols -1:
                return 1
            
            res = 0
            for dx, dy in [(0,1), (1,0)]:
                nx, ny = i + dx, j + dy
                if 0 <= nx < rows and 0 <= ny < cols: 
                    res += dfs(nx, ny)
            
            return res
        return dfs(0,0)
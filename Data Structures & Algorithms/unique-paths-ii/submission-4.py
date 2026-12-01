class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows, cols = len(obstacleGrid), len(obstacleGrid[0])
        from functools import cache

        @cache
        def dfs(i,j):
            if i == rows or j == cols:
                return 0
            if obstacleGrid[i][j] == 1:
                return 0
            if i == rows - 1 and j == cols -1:
                return 1
            
            return dfs(i+1, j) + dfs(i, j+1)
        return dfs(0,0)
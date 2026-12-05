class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] == 1 or grid[-1][-1] == 1:
            return -1
        from collections import deque

        q = deque()
        q.append([0,0])
        visited = set()
        visited.add((0,0))
        t = 1
        while q:
            for _ in range(len(q)):
                i, j  = q.popleft()
                if i == n-1 and j == n-1:
                    return t

                
                for di, dj in [[-1,-1],[-1,0],[-1,1],[0,-1],[0,1],[1,-1],[1,0],[1,1]]:
                    ni, nj = i + di, j + dj
                    if (ni,nj) not in visited and 0 <= ni < n and 0 <= nj < n and grid[ni][nj] == 0: 
                        visited.add((ni,nj))
                        q.append([ni,nj])

            t += 1
        
        return -1
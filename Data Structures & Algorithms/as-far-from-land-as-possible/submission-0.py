class Solution:
    def maxDistance(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        water = set()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    water.add((r,c))
        
        if len(water) == 0 or len(water) == rows * cols:
            return -1
        
        # multi-source bfs
        t = 0
        from collections import deque
        q = deque(water)
        remaining = rows * cols - len(water)
        while remaining > 0:
            t+=1
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
                    nr,nc = r+dr, c+dc
                    if 0<=nr<rows and 0<=nc<cols and (nr,nc) not in water:
                        water.add((nr,nc))
                        q.append((nr,nc))
                        remaining -= 1
        
        return t


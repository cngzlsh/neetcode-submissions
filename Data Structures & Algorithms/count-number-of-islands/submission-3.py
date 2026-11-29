class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # union find
        m, n = len(grid), len(grid[0])
        par = {(i,j):(i,j) for i in range(m) for j in range(n)}
        size = {(i,j):1 for i in range(m) for j in range(n)}

        def find(coord):
            while coord != par[coord]:
                par[coord] = par[par[coord]]
                coord = par[coord]
            return coord

        def union(c1, c2):
            p1, p2 = find(c1), find(c2)
            if p1 == p2:
                return False
            else:
                if size[p1] > size[p2]:
                    par[p2] = p1
                    size[p1] += size[p2]
                else:
                    par[p1] = p2
                    size[p2] += size[p1]
                return True
        
        islands = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == '0':
                    continue
                islands += 1
                if r-1 >=0 and grid[r-1][c] == '1':
                    islands -= union((r,c), (r-1,c))
                if c-1 >=0 and grid[r][c-1] == '1':
                    islands -= union((r,c), (r,c-1))
        
        return islands
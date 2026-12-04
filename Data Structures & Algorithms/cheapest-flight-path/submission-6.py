class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        from collections import defaultdict
        from functools import cache

        adjL = defaultdict(list)
        for i, j, p in flights:
            adjL[i].append([j,p])

        @cache
        def dfs(airport, remaining):
            if remaining < 0:
                return float('inf')
            if airport == dst:
                return 0
            
            res = float('inf')
            for dest, p in adjL[airport]:
                res = min(res, p + dfs(dest, remaining - 1))
            
            return res
        
        totalcost  =dfs(src, k+1)
        return totalcost if totalcost < float('inf') else -1
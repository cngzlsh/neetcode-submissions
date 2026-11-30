class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        from collections import defaultdict
        from functools import cache

        adjL = defaultdict(list)
        for i, j, c in flights:
            adjL[i].append((j,c))

        @cache
        def dfs(node, n):
            if node == dst:
                return 0
            
            if n > k:
                return float('inf')

            res = float('inf')
            for choice , cost in adjL[node]:
                res = min(res, cost + dfs(choice, n+1))
            
            return res
        
        output = dfs(src, 0)
        return output if output < float('inf') else -1
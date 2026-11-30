class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        from collections import defaultdict
        from functools import cache

        adjL = defaultdict(list)
        for i, j, c in flights:
            adjL[i].append((j,c))
        visited = set()
        visited.add(src)

        @cache
        def dfs(node, n):
            if node == dst:
                return 0
            
            if n > k:
                return float('inf')

            res = float('inf')
            for choice , cost in adjL[node]:
                if choice not in visited:
                    visited.add(choice)
                    res = min(res, cost + dfs(choice, n+1))
                    visited.remove(choice)
            
            return res
        
        output = dfs(src, 0)
        return output if output < float('inf') else -1
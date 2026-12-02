class Solution:
    def numSquares(self, n: int) -> int:
        from functools import cache
        _max = int(math.sqrt(n)) + 1

        @cache
        def dfs(i):
            if i == n:
                return 0
            if i > n:
                return float('inf')

            res = float('inf')
            for choice in range(_max, 0, -1):
                res =  min(1 + dfs(i + choice ** 2), res)
            
            return res
        
        return dfs(0)


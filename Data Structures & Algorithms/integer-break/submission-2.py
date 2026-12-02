class Solution:
    def integerBreak(self, n: int) -> int:
        from functools import cache

        @cache
        def dfs(n):
            if n == 1:
                return 1
            _max = n

            for i in range(1, n-1):
                _max = max(_max, dfs(i) * dfs(n-i))
            
            return _max
        
        return max(i * dfs(n-i) for i in range(1,n))
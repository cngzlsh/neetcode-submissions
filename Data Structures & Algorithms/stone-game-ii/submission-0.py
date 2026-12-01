class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        prefix = [0]        
        l = len(piles)
        for p in piles:
            prefix.append(prefix[-1] + p)
        from functools import cache

        @cache
        def dfs(i, m):
            
            if l - i <= 2*m:
                # allowed to take all remaining
                return prefix[l] - prefix[i]
            res = -1
            for choice in range(1, 2*m + 1):
                bob = dfs(i+choice, max(m, choice))
                res = max(res, prefix[-1] - prefix[i] - bob)
            
            return res
        
        return dfs(0, 1)

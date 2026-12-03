class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        from functools import cache

        @cache
        def dfs(i, bought):
            # day i, bought = True if can sell, False if can buy
            if i >= n:
                return 0
            
            res = float('-inf')
            if bought:
                # if bought: we can sell, or hold
                res = max(prices[i] + dfs(i+1, False), dfs(i+1, True))
            
            else:
                # if not bought: we can buy or hold
                res = max(-prices[i] + dfs(i+1, True), dfs(i+1, False))
            
            return res
        
        return dfs(0, False)
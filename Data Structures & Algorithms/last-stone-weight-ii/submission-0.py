class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        from functools import cache

        @cache
        def dfs(i, s):
            if i == len(stones):
                return abs(s)
            
            return min(dfs(i+1, s + stones[i]),
                        dfs(i+1, s- stones[i]))
        return dfs(0,0)
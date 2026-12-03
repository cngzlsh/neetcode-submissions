class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        from functools import lru_cache

        @lru_cache
        def dfs(s):
            if s == target:
                return 1
            if s > target:
                return 0
            
            res = 0
            for choice in nums:
                res += dfs(s+choice)
            
            return res
        
        return dfs(0)
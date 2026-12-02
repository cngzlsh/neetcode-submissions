class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        from functools import cache

        @cache
        def dfs(i):
            if i == target:
                return 1
            if i > target:
                return 0
            res = 0
            for num in nums:
                res += dfs(i+num)
            
            return res
        
        return dfs(0)
class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        from functools import lru_cache
        _sum = sum(nums)
        if _sum % k != 0: return False
        _sum = _sum // k

        @lru_cache(None)
        def backtrack(used, s):
            if all(used) and s == _sum:
                return True
            
            if s > _sum:
                return False

            if s == _sum:
                s = 0
            
            for i in range(len(nums)):
                if not used[i]:
                # Create a new immutable tuple with index i set to True
                    next_used = used[:i] + (True,) + used[i + 1:]
                    if backtrack(next_used, s + nums[i]):
                        return True
            
            return False
        
        return backtrack((False,) * len(nums), 0)
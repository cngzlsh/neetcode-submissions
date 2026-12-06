class Solution:
    def minCapability(self, nums: List[int], k: int) -> int:
        def canRob(capability):
            i = 0
            count = 0
            while i < len(nums):
                if nums[i] <= capability:
                    i += 2
                    count += 1
                else:
                    i += 1
                if count == k:
                    break
            return count == k
        
        l, r = min(nums), max(nums)
        

        while l <= r:
            m = l + (r - l) // 2
            if canRob(m):
                res = m
                r = m - 1
            else:
                l = m + 1
        return res # last time res is assigned is the result
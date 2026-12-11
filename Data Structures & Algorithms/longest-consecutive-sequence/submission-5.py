class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)

        if not nums: return 0
        res = 1
        
        for num in nums:
            # not a starting point
            if num - 1 in nums:
                continue
            
            curr = 1
            while num + 1 in nums:
                num = num + 1
                curr += 1
                res = max(res, curr)
        
        return res

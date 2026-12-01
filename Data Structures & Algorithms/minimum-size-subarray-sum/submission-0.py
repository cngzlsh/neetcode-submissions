class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        prefix = [0]
        for num in nums:
            prefix.append(prefix[-1] + num)
        
        # two pointers
        l, r, res = 0, 1, float('inf')
        while r <= len(nums) and l <= len(nums) -1:
            s = prefix[r] - prefix[l]
            if s >= target:
                res = min(res, r-l)
                l += 1
            else:
                r += 1
        
        return res if res < float('inf') else 0
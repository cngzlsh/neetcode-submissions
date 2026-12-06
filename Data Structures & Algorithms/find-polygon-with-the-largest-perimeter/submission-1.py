class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        nums.sort()
        prefix = [0]
        for num in nums:
            prefix.append(prefix[-1] + num)
        
        for i in range(len(nums)-1, 1, -1):
            if nums[i] < prefix[i]:
                return prefix[i+1]
        
        return -1
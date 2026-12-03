class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        res = 0

        odds = []
        for i, num in enumerate(nums):
            if num % 2 == 1:
                odds.append(i)
        
        if len(odds) < k:
            return 0
        
        for i in range(len(odds) - k + 1):
            if i == 0:
                l = (odds[i] - 0 + 1)
            else:
                l = odds[i] - odds[i-1]
            
            if i + k == len(odds):
                r = len(nums) - odds[i+k-1]
            else:
                r = odds[i+k] - odds[i+k-1]
            
            res += l * r
        
        return res



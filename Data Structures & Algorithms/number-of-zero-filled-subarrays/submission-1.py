class Solution:
    def zeroFilledSubarray(self, nums: List[int]) -> int:
        # find numbers of consecutive zeros
        counter = dict()
        curr = 0
        for n in nums:
            if n == 0:
                curr += 1
            else:
                if curr in counter:
                    counter[curr] += 1
                else:
                    counter[curr] = 1
                curr = 0
        
        # handle end case
        if curr > 0 and curr in counter:
            counter[curr] += 1
        else:
            counter[curr] = 1
        curr = 0
    
        # now compute number of subarrays
        res = 0
        for c in counter:
            res += counter[c] * c * (c+1) // 2
        
        return res
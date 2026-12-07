class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = [0]
        for num in nums:
            prefix.append(prefix[-1] + num)
        
        # subarray sum from i to j is prefix[j] - prefix[i] j - i = k: j = i + k
        hashmap = dict()
        res = 0
        for s in prefix:

                
            if s-k in hashmap:
                res += hashmap[s-k]
            
            if s in hashmap:
                hashmap[s] += 1
            else:
                hashmap[s] = 1
        return res

class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        def gcd(a, b):
            # returns True if gcd is greater than 1
            while b:
                a, b = b, a % b
            return True if a > 1 else False
        
        from collections import defaultdict
        adjL = defaultdict(list)
        # construct edge list
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if gcd(nums[i], nums[j]):
                    adjL[i].append(j)
                    adjL[j].append(i)
        
        # let's do union find?
        par = {i:i for i in range(len(nums))}
        size = {i:1 for i in range(len(nums))}

        def find(a):
            while a != par[a]:
                par[a] = par[par[a]]
                a = par[a]
            return a
        
        def union(a,b):
            pa, pb = find(a), find(b)
            if pa == pb:
                return False
            
            if size[pa] > size[pb]:
                size[pa] += size[pb]
                par[pb] = pa
            else:
                size[pb] += size[pa]
                par[pa] = pb
            
            return True
        
        for n in adjL:
            for ch in adjL[n]:
                union(n, ch)
        
        if max(size.values()) == len(nums):
            return True
        return False
class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        '''
        d, b, c, b, c, a:
        d:1 b:2 c:2 a:1
        '''
        from collections import Counter
        
        c = Counter(arr)
        cumu = 0
        for n in arr:
            if c[n] == 1:
                cumu += 1
            
            if cumu == k:
                return n

        return ""
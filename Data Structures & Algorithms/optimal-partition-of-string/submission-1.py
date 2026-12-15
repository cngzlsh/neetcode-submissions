class Solution:
    def partitionString(self, s: str) -> int:
        hashset = set()
        res = 0
        for ch in s:
            if ch not in hashset:
                hashset.add(ch)
            else:
                res += 1
                hashset = set()
                hashset.add(ch)
        
        return res + 1
class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        from collections import defaultdict, Counter
        c2 = defaultdict(int)
        for w in words2:
            c3 = Counter(w)
            for ch in c3:
                c2[ch] = max(c2[ch], c3[ch])

        res = []
        for w in words1:
            c1 = Counter(w)
            subset = True
            for ch, count in c2.items():
                if ch not in c1 or c1[ch] < count:
                    subset = False
            if subset:
                res.append(w)
        
        return res


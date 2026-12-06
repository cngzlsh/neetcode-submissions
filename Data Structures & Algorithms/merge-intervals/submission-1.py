class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        intervals.sort(key=lambda x:x[0])
        for s, e in intervals:
            if not res:
                res.append([s, e])
            else:
                laste = res[-1][1]
                if s <= laste:
                    res[-1] = [res[-1][0], max(e, laste)]
                else:
                    res.append([s,e])
        
        return res
                
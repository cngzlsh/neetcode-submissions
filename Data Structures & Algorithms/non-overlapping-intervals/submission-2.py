class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if len(intervals) == 1: return 0

        intervals.sort()
        _, last_e = intervals[0]
        res = 0
        for s, e in intervals[1:]:
            # check for overlap
            if s >= last_e:
                # no overlap
                last_e = e
            else:
                res += 1
                last_e = min(last_e, e)
        
        return res

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        before, after = [], []
        ns, ne = newInterval
        for s, e in intervals:
            if e < ns:
                before.append([s,e])
            elif ne < s:
                after.append([s,e])
            else:
                ns, ne = min(ns,s), max(ne,e)
        
        return before + [[ns,ne]] + after
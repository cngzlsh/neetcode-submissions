"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        if len(intervals) == 1: return 1

        res = 0
        rooms = 0
        intervals.sort(key=lambda x:x.start)
        minHeap = []

        for interval in intervals:
            s, e = interval.start, interval.end
            while minHeap and minHeap[0] <= s:
                heapq.heappop(minHeap)
                rooms -= 1
            else:
                rooms += 1
                heapq.heappush(minHeap, e)
                res = max(res, rooms)
        
        return res
                
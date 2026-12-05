class MyCalendar:
    def __init__(self):
        self.intervals = []

    def book(self, startTime: int, endTime: int) -> bool:
        l, r = 0, len(self.intervals)
        while l < r:                                   # first index with start >= startTime
            m = l + (r - l) // 2
            if self.intervals[m][0] >= startTime:
                r = m
            else:
                l = m + 1
        if l > 0 and self.intervals[l - 1][1] > startTime:
            return False                               # previous booking runs into ours
        if l < len(self.intervals) and self.intervals[l][0] < endTime:
            return False                               # next booking starts before ours ends
        self.intervals.insert(l, [startTime, endTime])
        return True
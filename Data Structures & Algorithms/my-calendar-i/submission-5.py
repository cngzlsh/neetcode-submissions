class MyCalendar:
    def __init__(self):
        self.intervals = []

    def book(self, startTime: int, endTime: int) -> bool:
        insert = len(self.intervals)
        found = False
        for i, (s, e) in enumerate(self.intervals):
            if s < endTime and startTime < e:
                return False
        
        self.intervals.insert(insert, [startTime, endTime])
        return True
            
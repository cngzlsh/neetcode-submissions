class MyCalendar:
    def __init__(self):
        self.intervals = []

    def book(self, startTime: int, endTime: int) -> bool:
        for a, b in self.intervals:
            if startTime < b and a < endTime:
                return False
        self.intervals.append((startTime, endTime))
        return True
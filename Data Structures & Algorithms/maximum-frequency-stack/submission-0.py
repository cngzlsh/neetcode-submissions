class FreqStack:

    def __init__(self):
        self.counter = {}
        self.heap = []
        self.index = 0

    def push(self, val: int) -> None:
        self.counter[val] = self.counter.get(val, 0) + 1
        heapq.heappush(self.heap, (-self.counter[val], -self.index, val))
        self.index += 1

    def pop(self) -> int:
        _, _, val = heapq.heappop(self.heap)
        self.counter[val] -= 1
        return val
        # first get the highest c


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()
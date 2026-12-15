class StockSpanner:
    # [7, 2, 1, 2]: day5 = 2: return 4

    def __init__(self):
        self.prices = []
        

    def next(self, price: int) -> int:
        self.prices.append(price)
        i = len(self.prices) - 2
        span = 1
        while i >= 0 and self.prices[i] <= self.prices[-1]:
            span += 1
            i -= 1
        return span

        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)
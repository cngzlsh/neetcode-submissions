class Solution:
    def nthUglyNumber(self, n: int) -> int:
        ugly = [1]
        for _ in range(n - 1):
            prev = ugly[-1]
            nxt = float('inf')
            for x in ugly:
                for f in (2, 3, 5):
                    if x * f > prev:
                        nxt = min(nxt, x * f)
                        break
            ugly.append(nxt)
        return ugly[-1]
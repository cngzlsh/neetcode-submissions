class Solution:
    def nthUglyNumber(self, n: int) -> int:
        ugly = [1]
        i2 = i3 = i5 = 0
        for _ in range(n - 1):
            a, b, c = ugly[i2] * 2, ugly[i3] * 3, ugly[i5] * 5
            nxt = min(a, b, c)
            ugly.append(nxt)
            if nxt == a: i2 += 1
            if nxt == b: i3 += 1
            if nxt == c: i5 += 1
        return ugly[-1]
class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        from collections import deque
        a, b = deque(firstList), deque(secondList)
        res = []
        while a and b:
            s = max(a[0][0], b[0][0])
            e = min(a[0][1], b[0][1])
            if s <= e:                          # they overlap (closed intervals)
                res.append([s, e])
            if a[0][1] < b[0][1]:               # discard the one that ends first
                a.popleft()
            else:
                b.popleft()
        return res

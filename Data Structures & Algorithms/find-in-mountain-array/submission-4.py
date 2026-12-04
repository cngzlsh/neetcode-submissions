class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        n = mountainArr.length()

        # step 1: find the peak
        l, r = 0, n - 1
        while l < r:
            m = l + (r - l) // 2
            if mountainArr.get(m) < mountainArr.get(m + 1):
                l = m + 1          # rising, so the peak is to the right of m
            else:
                r = m              # falling, so the peak is at m or to its left
        peak = l

        # step 2: ascending half [0, peak]
        l, r = 0, peak
        while l < r:
            m = l + (r - l) // 2
            v = mountainArr.get(m)
            if v < target:
                l = m + 1
            else:
                r = m
        if mountainArr.get(l) == target:
            return l

        # step 3: descending half [peak + 1, n - 1]
        l, r = peak + 1, n - 1
        while l < r:
            m = l + (r - l) // 2
            v = mountainArr.get(m)
            if v > target:
                l = m + 1          # still too big, go further right (smaller values)
            else:
                r = m
        if mountainArr.get(l) == target:
            return l

        return -1
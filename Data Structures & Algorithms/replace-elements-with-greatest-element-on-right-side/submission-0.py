class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        suffix = [-1]
        for a in arr[::-1]:
            suffix.append(max(a, suffix[-1]))
            # -1, 2, 2, 3, 5,5,5
        return suffix[::-1][1:]
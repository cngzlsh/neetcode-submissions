class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
        prev_color = [-1, None] # index, color
        res = 0
        for i, c in enumerate(colors):
            if c != prev_color[1]:
                prev_color = [i, c]
            else:
                # cost the minimum of the two
                if neededTime[i] > neededTime[prev_color[0]]:
                    res += neededTime[prev_color[0]]
                    prev_color = [i, c]
                else:
                    res += neededTime[i]
        
        return res

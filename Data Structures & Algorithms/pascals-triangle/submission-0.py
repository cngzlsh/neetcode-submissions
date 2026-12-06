class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        from functools import cache

        @cache
        def dfs(n):
            if n == 1:
                return [1]
            elif n == 2:
                return [1,1]
            else:
                res = [0] * n
                last = dfs(n-1)
                for i in range(n-1):
                    res[i] += last[i]
                    res[i+1] += last[i]

            return res 
        
        res = []
        for i in range(1, numRows+1):
            res.append(dfs(i))
        
        return res
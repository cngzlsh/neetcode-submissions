class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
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
        
        return dfs(rowIndex+1)
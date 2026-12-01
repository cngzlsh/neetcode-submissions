class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        from collections import defaultdict
        from functools import cache
        adjL = defaultdict(list)
        for i, j in prerequisites:
            adjL[i].append(j)
        
        @cache
        def dfs(i, j):
            if j in adjL[i]:
                return True
            
            for ch in adjL[i]:
                if dfs(ch, j): return True
            
            return False
        
        res = []
        for i, j in queries:
            res.append(dfs(i,j))
        
        return res
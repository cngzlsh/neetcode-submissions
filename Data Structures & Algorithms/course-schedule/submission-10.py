class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # 1 -> 2
        # |    |
        # v    v
        # 3 -> 4
        # 1: [2, 3], 2:[4], 3:[4]
        from collections import defaultdict
        adjL = defaultdict(list)
        for c, p in prerequisites:
            adjL[c].append(p)
        
        # topological sort
        visited, visiting = set(), set()
        def dfs(i):
            if i in visiting:
                return False
            if i in visited:
                return True
            
            visiting.add(i)
            for ch in adjL[i]:
                if not dfs(ch):
                    return False
            
            visited.add(i)
            visiting.remove(i)
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True
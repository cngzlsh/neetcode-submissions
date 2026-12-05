class Solution:
    def minimumTime(self, n: int, relations: List[List[int]], time: List[int]) -> int:
        from collections import defaultdict
        from functools import cache
        adjL = defaultdict(list)
        for before, after in relations:
            adjL[after].append(before)
        
        # topological sort
        order = []
        visited = set()
        def dfs(i):
            if i in visited:
                return 
            
            visited.add(i)
            for ch in adjL[i]:
                dfs(ch)
            
            order.append(i)
        
        for i in range(1, n+1):
            dfs(i)
        
        @cache
        def dfs2(i):
            if i not in adjL:
                return time[i-1]

            start = 0
            for pre in adjL[i]:
                start = max(start, dfs2(pre))
            return start + time[i-1]
        
        return max(dfs2(i) for i in range(1, n+1))
        

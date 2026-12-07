class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        from collections import defaultdict
        adjL = defaultdict(list)
        for eq, v in zip(equations, values):
            a, b = eq
            adjL[a].append([b, v])
            adjL[b].append([a, 1/v])

        def dfs(i, target, visited):
            if i not in adjL:
                return -1.0
                
            if i == target:
                return 1.0

            
            
            visited.add(i)

            for (ch, v) in adjL[i]:
                if ch not in visited:
                    sub = dfs(ch, target, visited)
                    if sub != -1.0:
                        return v * sub
            return -1.0
        
        output = []
        for i, j in queries:

            output.append(dfs(i,j, set()))

        return output
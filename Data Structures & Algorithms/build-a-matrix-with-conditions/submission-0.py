class Solution:
    def buildMatrix(self, k, rowConditions, colConditions):
        from collections import defaultdict

        def topo_sort(edges):
            adjL = defaultdict(list)
            for a, b in edges:
                adjL[a].append(b)

            visiting, visited = set(), set()
            order = []

            def dfs(i):
                if i in visited:
                    return True
                if i in visiting:
                    return False
                visiting.add(i)
                for ch in adjL[i]:
                    if not dfs(ch):
                        return False
                visiting.remove(i)
                visited.add(i)
                order.append(i)
                return True

            for i in range(1, k + 1):
                if not dfs(i):
                    return None
            return order[::-1]

        rowOrder = topo_sort(rowConditions)
        colOrder = topo_sort(colConditions)
        if rowOrder is None or colOrder is None:
            return []

        rowPos = {num: idx for idx, num in enumerate(rowOrder)}
        colPos = {num: idx for idx, num in enumerate(colOrder)}

        matrix = [[0] * k for _ in range(k)]
        for num in range(1, k + 1):
            matrix[rowPos[num]][colPos[num]] = num
        return matrix
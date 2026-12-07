class UnionFind:
    def __init__(self, n):
        self.par = {i:i for i in range(n)}
        self.size = {i:1 for i in range(n)}
    
    def find(self, a):
        while self.par[a] != a:
            self.par[a] = self.par[self.par[a]]
            a = self.par[a]
        return a
    
    def union(self, a, b):
        pa, pb = self.find(a), self.find(b)
        if pa == pb:
            return False
        if self.size[pa] > self.size[pb]:
            self.par[pb] = pa
            self.size[pa] += self.size[pb]
        else:
            self.par[pa] = pb
            self.size[pb] += self.size[pa]
        return True

class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        for i, edge in enumerate(edges):
            edge.append(i) # i, j, weight, edge_idx
        
        # kruskal's algorithm
        edges.sort(key=lambda x:x[2])
        mst_weight = 0
        unions = 0
        # build mst, find the minimum weight
        uf = UnionFind(n)
        for edge in edges:
            i, j, weight, _ = edge
            if uf.union(i,j):
                mst_weight += weight
                unions += 1
            if unions == n-1:
                break
        
        critical, pseudo = [], []
        for edge in edges:
            edge_i = edge[-1]

            # 1. exclude this edge: critical if the MST gets heavier or disconnects
            uf = UnionFind(n)
            weight, unions = 0, 0
            for i, j, w, idx in edges:
                if idx == edge_i:
                    continue
                if uf.union(i, j):
                    weight += w
                    unions += 1
                    if unions == n - 1:
                        break
            if unions < n - 1 or weight > mst_weight:
                critical.append(edge_i)
                continue

            # 2. force this edge in first: pseudo-critical if the MST weight is unchanged
            uf = UnionFind(n)
            i, j, w, _ = edge
            uf.union(i, j)
            weight, unions = w, 1
            for i, j, w, idx in edges:
                if uf.union(i, j):
                    weight += w
                    unions += 1
                    if unions == n - 1:
                        break
            if weight == mst_weight:
                pseudo.append(edge_i)

        return [critical, pseudo]
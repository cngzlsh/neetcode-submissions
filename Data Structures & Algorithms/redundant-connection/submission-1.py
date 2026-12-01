class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # use union find
        n = len(edges)
        par = {i:i for i in range(1, n+1)}
        size = {i:1 for i in range(1, n+1)}

        def find(a):
            while a != par[a]:
                par[a] = par[par[a]]
                a = par[a]
            return a
        
        def union(a, b):
            p1, p2 = find(a), find(b)
            if p1 == p2:
                return [a, b]
            
            if size[p1] > size[p2]:
                par[p2] = p1
                size[p1] += size[p2]
                return True
            
            else:
                par[p1] = p2
                size[p2] += size[p1]
                return True
            
        for i, j in edges:
            unionres = union(i, j)
            if unionres != True:
                return [i,j]
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        from collections import defaultdict
        import heapq
        adjL = defaultdict(list)
        for i, p1 in enumerate(points):
            for j, p2 in enumerate(points[i+1:]):
                dist = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
                adjL[i].append((j+i+1, dist))
                adjL[j+i+1].append((i, dist))
        
        res = 0
        minHeap = [(0, 0)]
        visited = set()
        
        while len(visited) <= len(points) - 1:
            d, p = heapq.heappop(minHeap)
            if p in visited:
                continue
            res += d
            visited.add(p)
            for neig, dist in adjL[p]:
                if neig not in visited:
                    heapq.heappush(minHeap, (dist, neig))
        
        return res
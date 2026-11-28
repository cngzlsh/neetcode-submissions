class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        import heapq
        from collections import defaultdict
        # organise into adjacency list
        adjl = defaultdict(list)
        for ui, vi, ti in times:
            adjl[ui].append([ti, vi])

        # Dijkstra's algorithm
        heap = [(0,k)]
        heapq.heapify(heap)
        visited = set()
        while heap and len(visited) < n:
            t, node = heapq.heappop(heap)
            if node not in visited:
                visited.add(node)
                for ti, vi in adjl[node]:
                    if vi not in visited:
                        heapq.heappush(heap, (t+ti, vi))
        return t if len(visited) ==n else -1


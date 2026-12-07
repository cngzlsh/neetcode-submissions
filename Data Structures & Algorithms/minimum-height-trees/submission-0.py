from collections import deque
from typing import List

class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]

        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        def height(root):
            q = deque([(root, -1)])        # (node, parent)
            h = -1
            while q:
                h += 1
                for _ in range(len(q)):
                    node, parent = q.popleft()
                    for nxt in adj[node]:
                        if nxt != parent:
                            q.append((nxt, node))
            return h

        heights = [height(i) for i in range(n)]
        best = min(heights)
        return [i for i, h in enumerate(heights) if h == best]
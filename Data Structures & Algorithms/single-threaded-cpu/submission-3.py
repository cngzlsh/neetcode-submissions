class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        from collections import deque
        import heapq
        # tasks: [enque time, process time]
        for i, t in enumerate(tasks):
            t.append(i)
        tasks.sort(key=lambda x:x[0])
        q = deque(tasks)
        time = q[0][0]
        minHeap = []
        res = []

        while q or minHeap:
            # process whatever is in the heap first
            while q and q[0][0] <= time:
                _, p, i = q.popleft()
                heapq.heappush(minHeap,[p, i])
            
            if not minHeap:
                time = q[0][0]
            else:
                p, i = heapq.heappop(minHeap)
                res.append(i)
                time += p
        return res
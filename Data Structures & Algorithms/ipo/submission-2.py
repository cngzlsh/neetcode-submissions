class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        import heapq
        minHeap = [[capital[i], profits[i]] for i in range(len(profits))]
        
        heapq.heapify(minHeap)
        
        
        t = 0
        netprof = float('-inf')
        candidates = []
        while t < k:
            
            while minHeap and minHeap[0][0] <= w:
                # take out all the viable projects
                cost, prof = heapq.heappop(minHeap)
                heapq.heappush(candidates, [-prof, cost])
            
            # chosen candidate with max net profit
            if not candidates:
                break
            prof, cost = heapq.heappop(candidates)
                
            # update res
            w -= prof
            t += 1

        
        return w
class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        import heapq
        meetings.sort()

        available = [i for i in range(n)]
        used = []
        count = [0] * n

        for start, end in meetings:
            # finish meetings
            while used and start >= used[0][0]:
                _, room_number = heapq.heappop(used)
                heapq.heappush(available, room_number)
            
            # if no meeting room is available
            if not available:
                end_time, room = heapq.heappop(used)
                end = end_time + (end - start)
                heapq.heappush(available, room)
            
            room = heapq.heappop(available)
            heapq.heappush(used, (end, room))
            count[room] += 1
            

        return count.index(max(count))

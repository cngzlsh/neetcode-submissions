class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        deadends = set(deadends)
        from collections import deque

        if '0000' in deadends: return -1

        q = deque([('0000', 0)])
        visited = set()
        visited.add('0000')
        
        while q:
            num, steps = q.popleft()
            
            if num == target:
                return steps

            for dx in (1, -1):
                for i in range(4):
                    if i == 0:
                        new = str((int(num[i]) + dx) % 10) + num[i+1:]
                    elif 1 <= i < 3:
                        new = num[:i] + str((int(num[i]) + dx) % 10) + num[i+1:]
                    else:
                        new = num[:i] + str((int(num[i]) + dx) % 10)
                    if new not in visited and new not in deadends:
                        visited.add(new)
                        q.append((new, steps + 1))
        
        return -1
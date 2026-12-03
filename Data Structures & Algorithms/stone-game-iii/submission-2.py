class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        from functools import lru_cache
        n = len(stoneValue)
        prefix = [0]
        for value in stoneValue:
            prefix.append(prefix[-1] + value)

        @lru_cache(None)
        def dfs(i):
            if i >= n:
                return 0
            
            res = float('-inf')
            for choice in range(1,4):
                opponent = dfs(i+choice)
                res = max(res, prefix[-1] - prefix[i] - opponent)
            
            return res
        
        # max for alice
        alice = dfs(0)
        if prefix[-1] - alice < alice:
            return 'Alice'
        elif prefix[-1] - alice > alice:
            return 'Bob'
        else:
            return 'Tie'
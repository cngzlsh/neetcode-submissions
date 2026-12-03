class Solution:
    def minDays(self, n: int) -> int:
        from functools import cache

        @cache
        def dfs(i):
            if i <= 1:
                return i
            
            # Eat (i % 2) oranges one-by-one to make it divisible by 2, then halve it (+1 day)
            eat_half = (i % 2) + 1 + dfs(i // 2)
            
            # Eat (i % 3) oranges one-by-one to make it divisible by 3, then take a third (+1 day)
            eat_two_thirds = (i % 3) + 1 + dfs(i // 3)
            
            return min(eat_half, eat_two_thirds)
        
        return dfs(n)

            
class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        from functools import cache

        @cache
        def dfs(r,g): #row i, glass j

            if r == 0 and g == 0: 
                return poured
            if r < 0 or g < 0 or g > r:
                return 0
            
            lp = max(0, dfs(r-1, g-1) - 1)
            rp = max(0, dfs(r-1, g) - 1)

            return (lp + rp) / 2
        
        return min(1, dfs(query_row, query_glass))

        

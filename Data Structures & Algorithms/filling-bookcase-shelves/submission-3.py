class Solution:
    def minHeightShelves(self, books: List[List[int]], shelfWidth: int) -> int:
        from functools import cache
        import sys
        sys.setrecursionlimit(10000)

        @cache
        def dfs(i, rowH, remaining):
            # ith book, current row height, remaining width
            if i == len(books):
                return 0
            
            w, h = books[i]
            if remaining >= w:
                # greedy: always use this row if not adding height
                if h <= rowH:
                    return dfs(i+1, rowH, remaining - w)

                # otherwise: can keep or start new row
                newRowH = max(h, rowH)
                keep = newRowH - rowH + dfs(i+1, newRowH, remaining - w)
                # new row
                newRow = h + dfs(i+1, h, shelfWidth - w)
                return min(keep, newRow)
            else:
                return h + dfs(i+1, h, shelfWidth - w)

        return dfs(0, 0, shelfWidth)
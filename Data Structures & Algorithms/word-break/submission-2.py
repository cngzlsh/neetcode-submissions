class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        from functools import cache
        # neetcode i=4: dfs(4) -> dfs(7)
        # applepenapple: dfs(5) dfs(8) dfs(13)
        wordDict = set(wordDict)
        l = len(s)

        @cache
        def dfs(i):
            if i == len(s):
                return True
            
            res = False
            for j in range(i+1, l+1):
                if s[i:j] in wordDict:
                    res = res or dfs(j)
            
            return res
        
        return dfs(0)
            

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        from functools import cache
        # neetcode i=4: dfs(4) -> dfs(7)
        # applepenapple: dfs(5) dfs(8) dfs(13)
        wordDict = set(wordDict)
        l = len(s)
        maxL = max([len(x) for x in wordDict])

        # @cache
        # def dfs(i):
        #     if i == len(s):
        #         return True
            
        #     res = False
        #     for j in range(i+1, l+1):
        #         if s[i:j] in wordDict:
        #             res = res or dfs(j)
            
        #     return res
        
        # return dfs(0)

        dp = [False] * (l+1)
        dp[l] = True
        for i in range(l-1, -1, -1):
            for j in range(i+1, min(l+1, i+1+maxL)):
                if s[i:j] in wordDict and dp[j]:
                    dp[i] = True
        
        return dp[0]
            

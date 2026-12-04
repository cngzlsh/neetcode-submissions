class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        from functools import cache
        wordDict = set(wordDict)

        @cache
        def dfs(i):
            if i == len(s):
                return [""]
            res = []
            for j in range(i, len(s)):
                w=s[i:j+1]
                if w not in wordDict:
                    continue
                strings = dfs(j+1)
                for substr in strings:
                    sentence = w
                    if substr:
                        sentence += ' ' + substr
                    res.append(sentence)
            
            return res
        
        return dfs(0)
                
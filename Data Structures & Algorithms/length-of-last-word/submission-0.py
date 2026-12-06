class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        last = 0
        i = 0
        while i < len(s):
            if s[i] != ' ':
                if i == 0 or s[i-1] == ' ':
                    last = 1
                else:
                    last += 1
            i += 1
                
        
        return last

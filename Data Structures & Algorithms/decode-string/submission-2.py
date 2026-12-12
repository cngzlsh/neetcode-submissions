class Solution:
    def decodeString(self, s: str) -> str:
        s = [ch for ch in s] # convert to list

        stack = []
        res = []

        for i, ch in enumerate(s):

            if ch == '[':
                stack.append([len(res), i])
            
            elif ch == ']':
                res_start, s_start = stack.pop()
                dec = 1
                count = 0
                for j in range(s_start-1, -1, -1):
                    if s[j] in '0123456789':
                        count = count + dec * int(s[j])
                        dec *= 10
                    else:
                        break

                res = res[:res_start] + res[res_start:] * count
                
            
            elif ch not in '0123456789':
                res.append(ch)
        
        return ''.join(res)
            


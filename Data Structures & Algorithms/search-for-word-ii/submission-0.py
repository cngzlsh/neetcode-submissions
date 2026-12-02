class TrieNode:
    def __init__(self, eow=False):
        self.neighbours = {}
        self.eow = eow

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        m, n = len(board), len(board[0])
        
        for word in words:
            head = root
            for ch in word:
                if ch in head.neighbours:
                    head = head.neighbours[ch]
                else:
                    head.neighbours[ch] = TrieNode()
                    head = head.neighbours[ch]
            head.eow = word
        
        def dfs(i,j, node):
            ch = board[i][j]
            if ch not in node.neighbours:
                return 

            nxt = node.neighbours[ch]
            if nxt.eow:
                res.append(nxt.eow)
                nxt.eow = False

            board[i][j] = '#'
            for di, dj in [(0,-1),(0,1),(1,0),(-1,0)]:
                ni, nj = i+di, j+dj
                if 0 <= ni < m and 0 <= nj < n and board[ni][nj] != '#':
                    dfs(ni,nj,nxt)
            
            board[i][j] = ch

            if not nxt.neighbours:               # prune exhausted branch
                del node.neighbours[ch]
                    
        res = []
        for i in range(m):
            for j in range(n):
                dfs(i,j,root)
        
        return res

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if beginWord == endWord: return 1
        if endWord not in wordList: return 0

        diff = lambda s1, s2: sum([s1[i] == s2[i] for i in range(len(s1))]) == len(s1) - 1

        from collections import deque
        # bidirectional bfs - visited1 from source, visited2 from 
        visited1, visited2 = {beginWord:0}, {endWord:0}
        q1 = deque([(beginWord,0)])
        q2 = deque([(endWord,0)])

        while q1 or q2:
            if q1:
                for _ in range(len(q1)):
                    w, t = q1.popleft()
                    

                    for word in wordList:
                        if word not in visited1 and diff(w, word):
                            visited1[word] = t + 1
                            if word in visited2:
                                return t + visited2[word] + 2
                            q1.append([word, t+1])
            if q2:
                for _ in range(len(q2)):
                    w, t = q2.popleft()
                    

                    for word in wordList:
                        if  word not in visited2 and diff(w, word):
                            visited2[word] = t+1
                            if word in visited1:
                                return t + visited1[word] + 2
                            q2.append([word, t+1])

        return 0                        

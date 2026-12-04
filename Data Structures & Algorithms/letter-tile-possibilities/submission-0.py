class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        import copy
        counter = dict()
        for t in tiles:
            if t in counter:
                counter[t] += 1
            else:
                counter[t] = 1
        
        res = set()

        def backtrack(path, i):
            nonlocal counter
            if i == len(tiles):
                if path != []:
                    res.add(''.join(path))
                return
            
            # don't choose anything
            backtrack(path, i+1)

            # choose one tile
            for t in counter:
                
                if counter[t] >= 1:
                    counter[t] -= 1
                    path.append(t)
                    backtrack(path, i+1)
                    path.pop()
                    counter[t] += 1
            
        backtrack([], 0)
        print(res)
        return len(res)

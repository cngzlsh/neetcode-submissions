class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        name, par, size = {}, {}, {}
        for acc in accounts:
            for email in acc[1:]:
                name[email] = acc[0]
                if email not in par:
                    par[email] = email
                    size[email] = 1
        
        def find(a):
            while a != par[a]:
                par[a] = par[par[a]]
                a = par[a]
            return a
        
        def union(a, b):
            pa, pb = find(a), find(b)
            if pa == pb:
                return False
            if size[pa] > size[pb]:
                par[pb] = pa
                size[pa] += size[pb]
                return True
            else:
                par[pa] = pb
                size[pb] += size[pa]
                return True
        
        for acc in accounts:
            first = acc[1]
            for email in acc[2:]:
                union(first, email)
        
        groups = defaultdict(list)
        for email in par:
            groups[find(email)].append(email)
        
        return [[name[root]] + sorted(es) for root, es in groups.items()]
class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        from collections import defaultdict
        hashmap = defaultdict(set)
        for email in emails:
            # split @
            local, domain = email.split('@')
            
            # process local
            local = local.split('+')[0]

            # process .
            local = ''.join(local.split('.'))

            hashmap[domain].add(local)

        res = 0
        for d in hashmap:
            res += len(hashmap[d])
        
        return res
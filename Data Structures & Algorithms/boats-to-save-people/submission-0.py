class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        # limit = 4, people = 1, 2, 3, 3
        l, r = 0, len(people) - 1
        count = 0
        while l < r:
            if people[l] + people[r] <= limit:
                l += 1
                r -= 1
            else:
                r -= 1
            count += 1
        
        if l == r:
            return count + 1
        else:
            return count

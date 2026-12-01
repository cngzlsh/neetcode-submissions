class Solution:
    def checkIfPrerequisite(self, numCourses, prerequisites, queries):
        adjL = [set() for _ in range(numCourses)]
        for pre, course in prerequisites:
            adjL[pre].add(course)

        done = [False] * numCourses

        def dfs(i):
            if done[i]:
                return
            for nxt in list(adjL[i]):        # snapshot: we mutate adjL[i] below
                dfs(nxt)
                adjL[i] |= adjL[nxt]         # inherit everything nxt can reach
            done[i] = True

        for i in range(numCourses):
            dfs(i)

        return [j in adjL[i] for i, j in queries]
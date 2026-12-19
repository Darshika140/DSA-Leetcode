
from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        n = numCourses
        adj = [[] for _ in range(n)]
        indegree=[0]*n

        for course, preq in prerequisites:
            adj[preq].append(course)
            indegree[course]+=1

        q = deque()
        for i in range(n):
            if indegree[i]==0:
                q.append(i)

        count=0
        while q:
            node = q.popleft()
            count+=1
            for neigh in adj[node]:
                indegree[neigh]-=1

                if indegree[neigh]==0:
                    q.append(neigh)

        return count==numCourses

        



       
        
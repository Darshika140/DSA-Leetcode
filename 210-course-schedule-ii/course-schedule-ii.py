
from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        adjlist=[[] for _ in range(numCourses)]
        indegree=[0]*numCourses

        q=deque()
        result=[]

        for courses, preq in prerequisites:
            adjlist[preq].append(courses)
            indegree[courses]+=1
        
        for i in range(numCourses):
            if indegree[i]==0:
                q.append(i)

        while q:
            node = q.popleft()
            result.append(node)

            for neigh in adjlist[node]:
                indegree[neigh]-=1
                if indegree[neigh]==0:
                    q.append(neigh)

        #Check for cycle
        if numCourses==len(result):
            return result
        return []



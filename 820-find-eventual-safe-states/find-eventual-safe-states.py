from collections import deque
class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        n = len(graph)
        #Calculate the outdegree
        outdegree =[0]*n
        for i in range(n):
            outdegree[i]=len(graph[i])

        #Reverse graph
        reverse_graph = [[] for _ in range(n)]
        for i in range(n):
            for neighbour in graph[i]:
                reverse_graph[neighbour].append(i)
        
        q= deque()
        for i in range(n):
            if outdegree[i]==0:
                q.append(i)

        safe =[]
        while q:
            node = q.popleft()
            safe.append(node)
            for neigh in reverse_graph[node]:
                outdegree[neigh]-=1

                if outdegree[neigh]==0:
                    q.append(neigh)
        return sorted(safe)


        
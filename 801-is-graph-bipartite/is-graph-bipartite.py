from collections import deque

class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        V = len(graph)
        color = [-1]*V
        for i in range(V):
            if color[i]==-1:
                q = deque([i])
                color[i]=0

                while q:
                    node = q.popleft()
                    for neighbour in graph[node]:
                        if color[neighbour]==-1:
                            color[neighbour]=1-color[node]
                            q.append(neighbour)

                        elif color[neighbour]==color[node]:
                            return False

        return True


        
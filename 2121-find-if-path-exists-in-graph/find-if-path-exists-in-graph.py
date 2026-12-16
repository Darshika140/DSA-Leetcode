class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        adj = [[] for _ in range(n)]

        #Build adjaceny list
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = set()
        def dfs(node):
            if node==destination:
                return True

            visited.add(node)

            for neighbour in adj[node]:
                if neighbour not in visited:
                    if dfs(neighbour):
                        return True
            return False
            
        return dfs(source)

        

        
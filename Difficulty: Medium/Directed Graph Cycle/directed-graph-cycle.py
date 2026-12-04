class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        visited = [0] * n
        path = [0] * n

        def dfs(node):
            visited[node] = 1
            path[node] = 1

            for nei in adj[node]:
                if not visited[nei]:
                    if dfs(nei):
                        return True
                elif path[nei]:
                    return True

            path[node] = 0
            return False

        for i in range(n):
            if not visited[i]:
                if dfs(i):
                    return True

        return False
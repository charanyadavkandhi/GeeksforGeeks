
class Solution:
    def isEulerCircuit(self, adj):
        n = len(adj)

        # Count vertices with odd degree
        odd = 0

        for i in range(n):
            if len(adj[i]) % 2 != 0:
                odd += 1

        # Check connectivity using DFS
        visited = [False] * n

        def dfs(node):
            visited[node] = True

            for neighbor in adj[node]:
                if not visited[neighbor]:
                    dfs(neighbor)

        # Find first vertex with non-zero degree
        start = -1
        for i in range(n):
            if len(adj[i]) > 0:
                start = i
                break

        # All vertices have degree zero
        if start == -1:
            return 2

        dfs(start)

        # Check whether all non-isolated vertices are connected
        for i in range(n):
            if len(adj[i]) > 0 and not visited[i]:
                return 0

        # Euler Circuit: all vertices have even degree
        if odd == 0:
            return 2

        # Euler Path: exactly two vertices have odd degree
        if odd == 2:
            return 1

        return 0

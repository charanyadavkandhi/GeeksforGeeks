
class Solution:
    def countSCC(self, adj):
        n = len(adj)
        visited = [False] * n
        stack = []

        # Step 1: DFS and store finishing order
        def dfs(node):
            visited[node] = True

            for nei in adj[node]:
                if not visited[nei]:
                    dfs(nei)

            stack.append(node)

        for i in range(n):
            if not visited[i]:
                dfs(i)

        # Step 2: Reverse the graph
        rev = [[] for _ in range(n)]

        for u in range(n):
            for v in adj[u]:
                rev[v].append(u)

        # Step 3: DFS on reversed graph
        visited = [False] * n
        count = 0

        def dfs_reverse(node):
            visited[node] = True

            for nei in rev[node]:
                if not visited[nei]:
                    dfs_reverse(nei)

        while stack:
            node = stack.pop()

            if not visited[node]:
                dfs_reverse(node)
                count += 1

        return count

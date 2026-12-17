
class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:

        # A tree must have exactly V-1 edges
        if len(edges) != V - 1:
            return False

        adj = [[] for _ in range(V)]

        # Build adjacency list
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited = [False] * V

        def dfs(node, parent):
            visited[node] = True

            for nei in adj[node]:
                if not visited[nei]:
                    if not dfs(nei, node):
                        return False
                elif nei != parent:
                    return False

            return True

        # Check cycles and connectivity
        if not dfs(0, -1):
            return False

        return all(visited)

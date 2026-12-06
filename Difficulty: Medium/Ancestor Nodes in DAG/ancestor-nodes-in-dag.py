
class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        V = len(adj)
        ans = [[] for _ in range(V)]

        for u in range(V):
            visited = [False] * V
            stack = [u]
            visited[u] = True

            while stack:
                node = stack.pop()

                for nei in adj[node]:
                    if not visited[nei]:
                        visited[nei] = True
                        ans[nei].append(u)
                        stack.append(nei)

        return ans

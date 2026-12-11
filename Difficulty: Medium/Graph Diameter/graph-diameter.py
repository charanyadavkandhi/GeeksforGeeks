from collections import deque

class Solution:
    def diameter(self, adj: list) -> int:

        def bfs(start):
            visited = [False] * len(adj)
            q = deque([(start, 0)])
            visited[start] = True

            farthest_node = start
            max_dist = 0

            while q:
                node, dist = q.popleft()

                if dist > max_dist:
                    max_dist = dist
                    farthest_node = node

                for neighbor in adj[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        q.append((neighbor, dist + 1))

            return farthest_node, max_dist

        # First BFS: Find the farthest node from node 0
        farthest, _ = bfs(0)

        # Second BFS: Find the maximum distance from that node
        _, diameter = bfs(farthest)

        return diameter

class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        n = len(adj)

        visited = [False] * n
        longest = -1

        for i in range(n):
            if visited[i]:
                continue

            current = i
            distance = {}
            steps = 0

            while current != -1 and not visited[current]:
                visited[current] = True
                distance[current] = steps
                steps += 1

                if not adj[current]:
                    current = -1
                else:
                    current = adj[current][0]

            if current != -1 and current in distance:
                cycle_length = steps - distance[current]
                longest = max(longest, cycle_length)

        return longest

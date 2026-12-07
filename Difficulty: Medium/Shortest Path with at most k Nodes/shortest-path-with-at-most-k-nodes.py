class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        INF = float('inf')
        dist = [INF] * V
        dist[src] = 0

        for _ in range(k + 1):
            temp = dist.copy()

            for u, v, w in edges:
                if dist[u] != INF:
                    temp[v] = min(temp[v], dist[u] + w)

            dist = temp

        return -1 if dist[dst] == INF else dist[dst]
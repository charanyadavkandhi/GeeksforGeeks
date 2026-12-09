
import heapq

class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        INF = float('inf')
        ans = INF

        for u in range(n):
            for v, w in adj[u]:

                # Process each undirected edge only once
                if u >= v:
                    continue

                # Dijkstra without using edge (u, v)
                dist = [INF] * n
                dist[u] = 0

                pq = [(0, u)]

                while pq:
                    d, node = heapq.heappop(pq)

                    if d > dist[node]:
                        continue

                    if node == v:
                        break

                    for nei, wt in adj[node]:

                        # Ignore the edge being removed
                        if (node == u and nei == v) or \
                           (node == v and nei == u):
                            continue

                        nd = d + wt

                        if nd < dist[nei]:
                            dist[nei] = nd
                            heapq.heappush(pq, (nd, nei))

                if dist[v] != INF:
                    ans = min(ans, dist[v] + w)

        return ans

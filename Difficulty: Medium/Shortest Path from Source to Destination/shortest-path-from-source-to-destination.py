class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        from heapq import heappush, heappop

        INF = float('inf')
        n = len(adj)

        g = [[] for _ in range(n + 1)]

        for i, nbrs in enumerate(adj, start=1):
            for j, w in nbrs:
                if i > j:
                    g[i].append((j, w))
                    g[j].append((i, w))

        dist = [INF] * (n + 1)
        dist[src] = 0
        parent = [[] for _ in range(n + 1)]

        q = [(0, src)]

        while q:
            w0, k = heappop(q)

            if w0 > dist[k]:
                continue

            if k == dest:
                break

            for i, w in g[k]:
                nd = w0 + w

                if dist[i] > nd:
                    dist[i] = nd
                    parent[i] = [k]
                    heappush(q, (nd, i))

                elif dist[i] == nd:
                    parent[i].append(k)

        if dist[dest] == INF:
            return [-1]

        children = [[] for _ in range(n + 1)]
        visited = [False] * (n + 1)

        q = [dest]
        visited[dest] = True

        while q:
            c = q.pop()

            for p in parent[c]:
                children[p].append(c)

                if not visited[p]:
                    visited[p] = True
                    q.append(p)

        path = []
        nxt = src

        while True:
            path.append(nxt)

            if nxt == dest:
                break

            nxt = min(children[nxt])

        return path
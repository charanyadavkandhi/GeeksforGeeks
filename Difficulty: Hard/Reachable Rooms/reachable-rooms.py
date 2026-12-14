class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        adj = [[] for _ in range(n + 1)]
        rev = [[] for _ in range(n + 1)]

        for u, v in gates:
            adj[u].append(v)
            rev[v].append(u)

        visited = [False] * (n + 1)
        order = []

        def dfs(u):
            visited[u] = True
            for v in adj[u]:
                if not visited[v]:
                    dfs(v)
            order.append(u)

        for i in range(1, n + 1):
            if not visited[i]:
                dfs(i)

        visited = [False] * (n + 1)
        component_id = [-1] * (n + 1)
        sizes = []

        def dfs_reverse(u, cid):
            visited[u] = True
            component_id[u] = cid
            sizes[cid] += 1

            for v in rev[u]:
                if not visited[v]:
                    dfs_reverse(v, cid)

        for u in reversed(order):
            if not visited[u]:
                sizes.append(0)
                dfs_reverse(u, len(sizes) - 1)

        k = len(sizes)

        if k == 1:
            return n

        outdegree = [0] * k

        for u, v in gates:
            a = component_id[u]
            b = component_id[v]

            if a != b:
                outdegree[a] += 1

        sinks = [i for i in range(k) if outdegree[i] == 0]

        if len(sinks) != 1:
            return 0

        return sizes[sinks[0]]
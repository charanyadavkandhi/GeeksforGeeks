class Solution:
    def longCommSubstr(self, s1, s2):
        n, m = len(s1), len(s2)
        if n == 0 or m == 0:
            return 0
        prev = [0] * (m + 1)
        best = 0
        for i in range(1, n + 1):
            cur = [0] * (m + 1)
            c = s1[i - 1]
            for j in range(1, m + 1):
                if c == s2[j - 1]:
                    cur[j] = prev[j - 1] + 1
                    if cur[j] > best:
                        best = cur[j]
            prev = cur
        return best

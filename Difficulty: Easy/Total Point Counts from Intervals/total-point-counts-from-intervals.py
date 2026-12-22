class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
          from itertools import accumulate
          changes = [0] * (n + 1)
          for l, r, count in intervals:
              changes[l] += count
              changes[r + 1] -= count
          changes.pop()
          return list(accumulate(changes))

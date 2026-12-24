class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
            from heapq import heappop, heappush
            curr_sum = max_len = start = 0
            curr_max = [(0, 0)]
            for end, a in enumerate(arr):
                heappush(curr_max, (-a, end))
                curr_sum += a
                while -curr_max[0][0] * (end - start + 1) - curr_sum > k:
                    curr_sum -= arr[start]
                    start += 1
                    while curr_max[0][1] < start:
                        heappop(curr_max)
                max_len = max(max_len, end - start + 1)
            return max_len

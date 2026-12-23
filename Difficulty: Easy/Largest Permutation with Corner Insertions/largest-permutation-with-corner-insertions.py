class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
           from collections import deque
           output = deque([arr[0]])
           for a in arr[1:]:
               if a >= output[0]:
                   output.appendleft(a)
               else:
                   output.append(a)
           return output
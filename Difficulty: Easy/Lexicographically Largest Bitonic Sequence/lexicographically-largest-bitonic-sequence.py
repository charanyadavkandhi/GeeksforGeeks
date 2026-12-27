class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
           # code here
           k = r-l+1
           if 2*k-1 < n:
               return [-1]

           # left (include peak) is x elements
           # n-x <= r-l => x >= n-(r-l) => x = max(n-(r-l), 2)
           x = max(n-(r-l), 2)
           left = list(range(r-x+1, r+1))
           right = list(range(r-1, r-(n-x)-1, -1))
           return left+right
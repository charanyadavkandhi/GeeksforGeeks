class Solution:
    def calc(self, arr: list[int], isMax: bool) -> int:
        n = len(arr)
        st = []
        res = 0

        for i in range(n + 1):
            while st and (
                i == n or
                (arr[st[-1]] <= arr[i] if isMax else arr[st[-1]] >= arr[i])
            ):
                j = st.pop()
                left = st[-1] if st else -1
                res += arr[j] * (j - left) * (i - j)

            st.append(i)

        return res

    def subarrayRanges(self, arr: list[int]) -> int:
        return self.calc(arr, True) - self.calc(arr, False)
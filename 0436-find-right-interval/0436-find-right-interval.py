class Solution:
    def findRightInterval(self, intervals: list[list[int]]) -> list[int]:
        ind = {}
        for index, interval in enumerate(intervals):
            ind[interval[0]] = index

        sorted_int = sorted(intervals, key=lambda x: x[0])

        ans = [-1] * len(intervals)


        def binarySearch(arr, target):
            low = 0
            high = len(arr) - 1
            num = -1

            while low <= high:
                mid = (low + high) // 2

                if arr[mid][0] >= target:
                    num = mid
                    high = mid - 1
                else:
                    low = mid + 1

            return num


        for i in range(len(sorted_int)):

            idx = binarySearch(sorted_int, sorted_int[i][1])

            if idx != -1:
                original_index = ind[sorted_int[i][0]]
                next_original_index = ind[sorted_int[idx][0]]

                ans[original_index] = next_original_index

        return(ans)
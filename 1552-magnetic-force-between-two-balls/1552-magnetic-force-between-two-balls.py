class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        low = 1
        high = max(position)-min(position)

        position.sort()

        def wePlace(arr, dist, cows):
            first = arr[0]
            cowCnt = 1

            for i in range(1, len(position)):
                if arr[i] - first >= dist:
                    first = arr[i]
                    cowCnt += 1
            if cowCnt >= cows:
                return True
            else:
                return False


        while high>=low:
            mid = (low+high)//2

            if wePlace(position, mid, m):
                low = mid+1
            else:
                high = mid-1
        return low-1

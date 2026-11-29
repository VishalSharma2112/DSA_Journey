class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        peak = -1
        n = len(arr)-1

        if arr[n] > arr[n-1]:
            return high
        if arr[0] > arr[1]:
            return 0

        low = 1
        high = n-1

        while high>=low:
            mid = (high+low)//2
            if arr[mid] > arr[mid-1] and arr[mid] > arr[mid+1]:
                return mid
            if arr[mid] >= arr[low]:
                if arr[mid-1] < arr[mid]:
                    low = mid+1
                else:
                    high = mid-1
            else:
                if arr[mid] > arr[mid+1]:
                    high = mid-1
                else:
                    low = mid+1

        return high
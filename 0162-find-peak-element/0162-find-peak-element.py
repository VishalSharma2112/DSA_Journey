class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        peak = -1
        n = len(nums)-1

        if len(nums)==1:
            return 0
        if nums[n] > nums[n-1]:
            return n
        if nums[0] > nums[1]:
            return 0

        low = 1
        high = n-1

        while high>=low:
            mid = (high+low)//2
            if nums[mid] > nums[mid-1] and nums[mid] > nums[mid+1]:
                return mid
            if nums[mid] >= nums[low]:
                if nums[mid-1] < nums[mid]:
                    low = mid+1
                else:
                    high = mid-1
            else:
                if nums[mid] > nums[mid+1]:
                    high = mid-1
                else:
                    low = mid+1

        return high
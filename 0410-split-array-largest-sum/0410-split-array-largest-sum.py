class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        low = max(nums)
        high = sum(nums)

        if k == len(nums):
            return low

        def splits(arr, add):
            temp_sum = 0
            parts = 0

            for i in range(len(nums)):
                temp_sum += nums[i]

                if temp_sum > add:
                    parts += 1
                    temp_sum = arr[i]

            if temp_sum:
                parts += 1
            
            if parts > k:
                return True
            else:
                return False
            

        while low <= high:
            mid = (low+high)//2

            if splits(nums, mid):
                low = mid+1
            else:
                high = mid-1
        return low
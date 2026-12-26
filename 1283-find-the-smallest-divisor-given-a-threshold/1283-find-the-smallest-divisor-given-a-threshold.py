class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        high = max(nums)
        low = 1

        if threshold == len(nums):
            return high

        def divisor(arr, num):
            temp_sum = 0
            for j in range(len(nums)):
                temp_sum += nums[j]//num
                if nums[j]%num != 0:
                    temp_sum += 1
            return temp_sum

        while low<=high:
            mid = (high+low)//2

            if divisor(nums, mid)>threshold:
                low = mid+1
            else:
                high = mid-1
            
        return low

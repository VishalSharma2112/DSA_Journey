
class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        n = len(nums)

        def countDig(num):
            temp = 0
            while num:
                temp += num % 10
                num //= 10
            return temp

        arr = []
        for num in nums:
            arr.append(countDig(num))

        temp = 0
        freq = {}

        gap = max(d, 1)

        for j in range(n):
            i = j - gap

            if i >= 0:
                freq[arr[i]] = freq.get(arr[i], 0) + 1

            temp += freq.get(arr[j], 0)

        return temp

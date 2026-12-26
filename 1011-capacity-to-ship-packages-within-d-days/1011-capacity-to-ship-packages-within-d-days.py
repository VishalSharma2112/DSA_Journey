class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)

        def Fweight(arr, weight):
            load = 0
            day_cnt = 0
            for j in range(len(weights)):
                load += weights[j]
                if load > weight:
                    load = weights[j]
                    day_cnt += 1
            if load:
                day_cnt += 1
            return day_cnt
            

        while low <= high:
            mid = (high+low)//2

            if Fweight(weights, mid) > days:
                low = mid+1
            else:
                high = mid-1


        return low

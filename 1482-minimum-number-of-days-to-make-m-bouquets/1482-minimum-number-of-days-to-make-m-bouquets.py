class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        if len(bloomDay) < m*k:
            return -1
        start = min(bloomDay)
        end = max(bloomDay)

        def bouq(arr, day):
            count = 0
            bouq = 0
            for j in range(len(bloomDay)):

                if bloomDay[j] <= day:
                    count += 1
                else:
                    bouq = bouq + count//k
                    count = 0

            bouq += count//k 
            return bouq         

        while(start<=end):
            mid = (start+end)//2

            if bouq(bloomDay, mid) < m:
                start = mid+1
            else:
                end = mid-1
        return start
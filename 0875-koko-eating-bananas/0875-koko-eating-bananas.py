class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)
        ans = float('inf')
        while(low<=high):
            mid = (low+high)//2
            cnt = 0
            print(low, high, mid)
            for i in range(len(piles)):
                time = piles[i]//mid
                if piles[i]%mid != 0:
                    time += 1
                cnt += time
            if cnt>h:
                low = mid+1
            else:
                ans = mid
                high = mid-1
        return ans

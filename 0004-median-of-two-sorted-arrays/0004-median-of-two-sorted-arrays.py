class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:

        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        high = len(nums1)
        grt = len(nums1) + len(nums2)
        low = 0

        while low <= high:

            mid = (low + high) // 2

            p1 = mid
            p2 = (grt + 1) // 2 - p1

            l1 = nums1[p1 - 1] if p1 > 0 else float('-inf')
            r1 = nums1[p1] if p1 < len(nums1) else float('inf')

            l2 = nums2[p2 - 1] if p2 > 0 else float('-inf')
            r2 = nums2[p2] if p2 < len(nums2) else float('inf')

            if l1 <= r2 and l2 <= r1:

                if grt % 2 == 0:
                    return (max(l1, l2) + min(r1, r2)) / 2

                else:
                    return max(l1, l2)

            elif l1 > r2:
                high = mid - 1

            else:
                low = mid + 1

        return 0
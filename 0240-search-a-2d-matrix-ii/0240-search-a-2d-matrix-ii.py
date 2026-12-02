class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def bs(arr):
            high = len(arr)-1
            low = 0

            while high>=low:
                mid = (high+low)//2

                if arr[mid] == target:
                    return True
                elif target > arr[mid]:
                    low = mid+1
                else:
                    high = mid-1
            return False
        ans = False
        for i in range(len(matrix)):
            if target >= matrix[i][0] and target <= matrix[i][-1]:
                if bs(matrix[i]):
                    return True

        return False
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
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

        high_row = len(matrix)-1
        low_row = 0

        while high_row>=low_row:
            mid = (high_row+low_row)//2

            if target >= matrix[mid][0] and target <= matrix[mid][-1]:
                return bs(matrix[mid])
            elif target < matrix[mid][0]:
                high_row = mid-1
            else:
                low_row = mid+1

        return False
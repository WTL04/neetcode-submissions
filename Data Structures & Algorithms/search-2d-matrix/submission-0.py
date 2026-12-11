class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        """
        u: return true if target in matrix

        m:
            - binary search because 2d matrix rows are sorted non decreasing order
            - needs to run in O(log(m * n)) which is time complexity of binary search

        i:

            treat 2d binary search as 1d, then convert into 2d coords

            get m size
            get n size 
            
            left pointer to (0, 0)
            right pointer to (m - 1, n - 1)

            mid = (right + left) // 2

            conversion
            row = mid // n
            col = mid % n

        """

        m = len(matrix)
        n = len(matrix[0])

        left = 0
        right = (m * n) - 1

        while left <= right:
            mid = (right + left) // 2

            # conversion
            mid_row = mid // n
            mid_col = mid % n

            value = matrix[mid_row][mid_col]

            if value == target:
                return True
            elif value < target:
                left = mid + 1
            elif value > target:
                right = mid - 1

        return False









            
class Solution:
    def findLonelyPixel(self, picture: List[List[str]]) -> int:
        """
        i:
            - row array that tracks number of 'B' in each row
            - col array that tracks number of 'B' in each col

            iterate one pass through grid
                track number 'b' per row
                track number 'b' per col

                update row and col array

            iterate second pass through grid
                count only if (row, col) for 'B' has only 1 count in both row and col arrays
                skip 'W'
            
            return count
        """
        row_length = len(picture)
        col_length = len(picture[0])
        row_array = [0] * row_length
        col_array = [0] * col_length

        # count number of 'B' pixels per row and col
        for i in range(row_length):
            for j in range(col_length):

                if picture[i][j] == 'B':
                    row_array[i] += 1
                    col_array[j] += 1

        # count total lonely pixels
        lonely_count = 0 
        for i in range(row_length):
            for j in range(col_length):
               if row_array[i] == 1 and col_array[j] == 1 and picture[i][j] == 'B':
                lonely_count += 1

        return lonely_count

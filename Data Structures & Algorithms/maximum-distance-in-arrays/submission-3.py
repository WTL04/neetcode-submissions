class Solution:
    def maxDistance(self, arrays: List[List[int]]) -> int:
        
        """
        u:
            - arr in arrays sorted in ascending order
            - find MAX distance between arrays
                - pick an number A from one array and B from another array
                - distance = |A-B|
            - since in ascending order, max distance is guarenteed to be:
                - first num of one array
                - last num of another array

        m - greedy, due to chosing the extremes

        i: 



        """

        min_val = arrays[0][0] # track smallest possible val, start with first array
        max_val = arrays[0][-1] # track largest possible val start with first array
        result = 0

        for i in range(1, len(arrays)):
            # skip empty arrays
            if arrays[i] is None:
                continue

            n = len(arrays[i])

            curr_min, curr_max = arrays[i][0], arrays[i][n-1]
            distance = max(
                abs(min_val - curr_max),
                abs(max_val - curr_min)
            )

            result = max(result, distance)
            

            min_val = min(min_val, curr_min)
            max_val = max(max_val, curr_max)

        return result

class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        """
        u: 
            - duplicates in nums
            - no duplicate subsets in results

        m: dfs back tracking problem 

        i:
            - traverse in pre order dfs
            - check if subset is alreay in res
                - if not, then append to result
        """
        n = len(nums) 
        res = []

        nums.sort() # group duplicates together 

        def dfs(depth, state):
            if depth == n:
                res.append(list(state)) # append a copy
                return
            
            state.append(nums[depth]) # add to state
            dfs(depth + 1, state) # continue exploring
            state.pop() # backtrack by removing most recent item

            # check for duplicates
            while depth + 1 < n and nums[depth] == nums[depth + 1]:
                depth += 1
            # continue exploring after skipping duplicates
            dfs(depth + 1, state)

        dfs(0, [])
        return res
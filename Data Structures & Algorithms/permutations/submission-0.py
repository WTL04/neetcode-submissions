class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        used = [False] * n # tracks visited
        
        def dfs(depth, state):
            # reach end of list
            if depth == n:
                # append a COPY of state
                res.append(list(state))
                return

            for i in range(n):
                if not used[i]:
                    state[depth] = nums[i]
                    used[i] = True

                    dfs(depth + 1, state)

                    used[i] = False # backtrack

        state = [-1] * n
        dfs(0, state)
        return res

                



             

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(i, combination, curr_val):
            if i >= len(nums):
                if curr_val == target:
                    res.append(combination.copy())
                return
            else:
                if curr_val == target:
                    res.append(combination.copy())
                elif curr_val < target:
                    # Include this element
                    dfs(i, combination + [nums[i]], curr_val + nums[i])

                    # Move on to the next element
                    dfs(i + 1, combination, curr_val)
                return
        
        dfs(0, [], 0)
        return res

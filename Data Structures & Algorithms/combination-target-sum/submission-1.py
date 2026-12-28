class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(i, combination):
            if i >= len(nums):
                if sum(combination) == target:
                    res.append(combination.copy())
                return
            else:
                if sum(combination) == target:
                    res.append(combination.copy())
                elif sum(combination) < target:
                    # Include this element
                    dfs(i, combination + [nums[i]])

                    # Move on to the next element
                    dfs(i + 1, combination)
                return
        
        dfs(0, [])
        return res

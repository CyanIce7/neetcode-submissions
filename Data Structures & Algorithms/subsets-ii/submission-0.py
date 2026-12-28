class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        def dfs(i, subset):
            if i >= len(nums):
                res.append(subset)
            else:
                # Include
                dfs(i + 1, subset.copy() + [nums[i]])

                # Exclude
                j = i
                while i < len(nums) and nums[i] == nums[j]:
                    i += 1
                dfs(i, subset.copy())
        
        dfs(0, [])
        return res


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def dfs(permutation: List[int], remaining: set):
            if len(remaining) == 1:
                res.append(permutation + list(remaining))
            else:
                for i in remaining:
                    temp = remaining.copy()
                    temp.remove(i)
                    dfs(permutation + [i], temp)
        dfs([], set(nums))
        return res

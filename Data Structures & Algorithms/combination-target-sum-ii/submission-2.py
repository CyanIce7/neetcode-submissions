class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        def dfs(i, combination, curr_val):
            if i >= len(candidates):
                if curr_val == target:
                    res.append(combination)
            elif candidates[i]:
                if curr_val == target:
                    res.append(combination)
                elif curr_val < target:
                    dfs(i + 1, combination + [candidates[i]], curr_val + candidates[i])
                    while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                        i += 1
                    dfs(i + 1, combination, curr_val)
        dfs(0, [], 0)
        return res
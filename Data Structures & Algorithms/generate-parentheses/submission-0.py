class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def dfs(opens_left, closes_needed, string):
            if opens_left == 0 and closes_needed == 0:
                res.append(string)
            elif closes_needed == 0:
                dfs(opens_left - 1, closes_needed + 1, string + "(")
            else:
                # Current state: opens_left >= 1 and closes_needed >= 1
                # Open bracket:
                if opens_left >= 1:
                    dfs(opens_left - 1, closes_needed + 1, string + "(")
                # Close bracket:
                dfs(opens_left, closes_needed - 1, string + ")")
        dfs(n, 0, "")
        return res


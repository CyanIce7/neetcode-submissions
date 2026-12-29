class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def isPalindrome(t):
            b = 0
            e = len(t) - 1
            while b < e:
                if t[b] != t[e]:
                    return False
                b += 1
                e -= 1
            return True
        
        res = []
        def dfs(s, ptr, subset):
            if ptr >= len(s):
                res.append(list(subset))
            else:
                subset[-1] += s[ptr]
                if ptr == len(s) - 1:
                    if isPalindrome(subset[-1]):
                        dfs(s, ptr + 1, subset)
                    return
                if isPalindrome(subset[-1]):
                    # Start a new string
                    dfs(s, ptr + 1, list(subset) + [""])
                    # Continue with the current string
                    dfs(s, ptr + 1, list(subset))
                else:
                    # Must continue with the current string
                    dfs(s, ptr + 1, list(subset))
        
        dfs(s, 0, [""])
        return res

            
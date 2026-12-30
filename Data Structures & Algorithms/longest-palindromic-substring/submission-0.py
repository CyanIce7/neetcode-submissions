class Solution:
    def longestPalindrome(self, s: str) -> str:
        res_l, res_r = 0, 0

        for i in range(len(s)):
            # Odd length
            b = i - 1
            e = i + 1
            while b >= 0 and e < len(s):
                if s[b] == s[e]:
                    b -= 1
                    e += 1
                else:
                    break
            b += 1
            e -= 1
            if e - b > res_r - res_l:
                res_l, res_r = b, e
            
            # Even length
            b = i
            e = i + 1
            while b >= 0 and e < len(s):
                if s[b] == s[e]:
                    b -= 1
                    e += 1
                else:
                    break
            b += 1
            e -= 1
            if e - b > res_r - res_l:
                res_l, res_r = b, e

        return s[res_l:res_r+1]


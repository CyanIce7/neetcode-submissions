class Solution:
    def isPalindrome(self, s: str) -> bool:
        b = 0
        e = len(s) - 1
        while b < e:
            while not s[b].lower().isalnum() and b < e:
                b += 1
            while not s[e].lower().isalnum() and b < e:
                e -= 1
            if s[b].lower() != s[e].lower():
                return False
            b += 1
            e -= 1
        return True

        
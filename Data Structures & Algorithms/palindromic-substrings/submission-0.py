class Solution:
    def countSubstrings(self, s: str) -> int:
        res = len(s)
        for i in range(len(s)):
            # Check for odd length
            b = i - 1
            e = i + 1
            while b >= 0 and e < len(s):
                if s[b] == s[e]:
                    res += 1
                    b -= 1
                    e += 1
                else:
                    break
            
            # Check for odd length
            b = i
            e = i + 1
            while b >= 0 and e < len(s):
                if s[b] == s[e]:
                    res += 1
                    b -= 1
                    e += 1
                else:
                    break
        
        return res
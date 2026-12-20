class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            hash_table = {}
            for i in range(len(s)):
                if s[i] in hash_table:
                    hash_table[s[i]] += 1
                else:
                    hash_table[s[i]] = 1
            for i in range(len(t)):
                print(t[i])
                if t[i] in hash_table:
                    if hash_table[t[i]] == 0:
                        return False
                    hash_table[t[i]] -= 1
                else:
                    return False
            return True

        
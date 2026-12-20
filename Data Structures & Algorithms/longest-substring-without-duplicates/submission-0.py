class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        b = 0
        e = 0
        max_so_far = 0
        char_seen = set()
        while e < len(s):
            if s[e] not in char_seen:
                char_seen.add(s[e])
                e += 1
                max_so_far = max(max_so_far, e - b)
            else:
                while s[b] != s[e]:
                    char_seen.remove(s[b])
                    b += 1
                b += 1
                e += 1
        return max_so_far
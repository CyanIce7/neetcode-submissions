class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_dict = {}
        for string in strs:
            chars = self.countChar(string)
            if chars not in anagrams_dict:
                anagrams_dict[chars] = [string]
            else:
                anagrams_dict[chars].append(string)

        return list(anagrams_dict.values())

    def countChar(self, s: str):
        chars = [0] * 26
        for char in s:
            chars[ord(char) - ord("a")] += 1
        return tuple(chars)

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]
        length = len(prefix)
        for i in range(1, len(strs)):
            while len(strs[i]) < length or strs[i][0:length] != prefix:
                prefix = prefix[0:length - 1]
                length -= 1
        
        return prefix
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if strs[0][0:2] == strs[1][0:2]:
            return (strs[0][0:2])
        else:
            return ""
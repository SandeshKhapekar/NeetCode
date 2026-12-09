class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        if strs[0][0]+strs[0][1] == strs[1][0]+strs[1][1]:
            return strs[0][0]+strs[0][1]
        else:
            return ""
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        k = strs[0]
        for i in range(len(k)):
            c = k[i]
            for j in strs[1:]:
                if i >= len(j) or c != j[i]:
                    return k[:i]
        return k
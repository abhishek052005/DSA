class Solution:
    def strStr(self, haystack: str, needle: str) -> int:

        l = []
        n = len(haystack)
        m = len(needle)
        for i in range(n-m+1):
            c = haystack[i:m+i]
            l.append(c)

        for ind,i in enumerate(l):
            if i == needle:
                return ind

        return -1
                

                
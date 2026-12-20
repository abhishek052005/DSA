class Solution:
    def firstUniqChar(self, s: str) -> int:
        f = {}
        for i in s:
            if i in f:
                f[i] +=1 
            else:
                f[i] = 1
        for i, j in f.items():
            if j == 1:
                return s.index(i)
        return -1


        
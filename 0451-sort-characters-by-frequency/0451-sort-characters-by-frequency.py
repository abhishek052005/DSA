class Solution:
    def frequencySort(self, s: str) -> str:
        f ={}
        for i in s:
            if i in f:
                f[i] += 1
            else:
                f[i] = 1
        f = dict(sorted(f.items(), key=lambda item:item[1], reverse=True))
        r = ""
        for i,j in f.items():
            r += i*j
        return r
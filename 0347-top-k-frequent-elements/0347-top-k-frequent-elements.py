class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        f = {}
        for i in nums:
            if i in f:
                f[i] += 1
            else:
                f[i] = 1
        s = dict(sorted(f.items(),key=lambda item:item[1],reverse=True))
        return list(s.keys())[:k]

         
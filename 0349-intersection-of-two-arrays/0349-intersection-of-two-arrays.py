class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        f = {}
        l = []
        for i in nums1:
            f[i]=1
        for i in nums2:
            if i in f:
                f[i]+=1
        for i in f:
            if f[i] >1:
                l.append(i)
        return l
        

        
class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        c = Counter(nums1)
        ans = []
        for i in nums2:
            if c[i]>0:
                ans.append(i)
                c[i] -=1                    
        return ans
        
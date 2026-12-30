class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        pos = []
        neg = []
        ans = []
        for i in nums:
            if i > 0:
                pos.append(i)
            else:
                neg.append(i)
        for i in range(len(pos)):
            ans.append(pos[i])
            ans.append(neg[i])
        return ans
        
        
        
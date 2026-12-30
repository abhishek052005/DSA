class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        dic = {}
        n = len(nums)
        ans =[]
        for i in nums:
            if i in dic:
                dic[i] += 1
            else:
                dic[i] = 1
        for i,j in dic.items():
            if j>(n//3):
                ans.append(i)
        return ans

        
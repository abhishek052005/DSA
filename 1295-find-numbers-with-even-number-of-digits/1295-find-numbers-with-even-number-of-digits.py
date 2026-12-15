class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count = 0
        for i in nums:
            c = 0
            while i>0:
                i = i // 10
                c += 1
            if c % 2 == 0:
                count += 1

        return count
        
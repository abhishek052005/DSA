class Solution:
    def check(self, nums: list[int]) -> bool:
        so = sorted(nums)
        for i in range(len(nums)):
            if nums[i:] + nums[:i] == so:
                return True
        return False
        
from collections import Counter

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        freq = Counter(nums)
        count = 0
        for x in nums:
            if freq[x] == 0:
                continue
            freq[x] -= 1
            c = k - x
            if freq[c] > 0:
                freq[c] -= 1
                count += 1
        return count
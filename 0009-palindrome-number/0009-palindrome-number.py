class Solution:
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        n = len(s)
        # i = 0
        # j = n-1
        # while i<j:
        #     if s[i] == s[j]:
        #         i +=1
        #         j -=1
        #     else:
        #         return False
        k = s[::-1]
        if k == s:
            return True
        return False

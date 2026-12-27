class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        new = ""
        n = len(s)
        for i in range(n):
            if s[i] == goal[0]:
                new = s[i:n]+s[:i]
            if new == goal:
                return True
        return False
        
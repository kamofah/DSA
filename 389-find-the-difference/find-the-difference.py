class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        s = sorted(s)
        t = sorted(t)

        i = 0
        while i < len(s):
            if t[i] != s[i]:
                return t[i]
            i = i + 1
        return t[i]
            
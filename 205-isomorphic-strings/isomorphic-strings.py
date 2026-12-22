from collections import Counter

class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        sHash = {}
        for i in range(len(s)):
            if s[i] not in sHash:
                sHash[s[i]] = [i]
            else:
                sHash[s[i]].append(i)

        tHash = {}
        for i in range(len(s)):
            if t[i] not in tHash:
                tHash[t[i]] = [i]
            else:
                tHash[t[i]].append(i)

        return list(tHash.values()) == list(sHash.values())

     
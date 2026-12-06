class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        countt,counts = {},{}

        for i in range(len(s)):
            if s[i] not in counts:
                counts[s[i]] = i
            if t[i] not in countt:
                countt[t[i]] = i
            if countt[t[i]] != counts[s[i]]:
                return False
        return True
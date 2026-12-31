class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hs = set()

        i, j = 0, 0
        ml = 0

        while j < len(s):
            if s[j] not in hs:
                hs.add(s[j])
            else:
                while s[j] in hs:
                    hs.remove(s[i])
                    i +=1
                hs.add(s[j])
            j+=1
            ml = max(ml, j-i)
        return ml
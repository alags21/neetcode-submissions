class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        # smap = {}
        # tmap = {}
        # if len(s) != len(t):
        #     return False

        # for i in range(len(s)):
        #     smap[s[i]] = 1 + smap.get(s[i], 0)
        #     tmap[t[i]] = 1 + tmap.get(t[i], 0)
        
        # return smap == tmap

        counts = [0] * 26
        if len(t) != len(s):
            return False

        for i in range(len(s)):
            counts[ord(s[i])-ord('a')] += 1
            counts[ord(t[i]) - ord('a')] -= 1
        
        for c in counts:
            if c != 0:
                return False

        return True
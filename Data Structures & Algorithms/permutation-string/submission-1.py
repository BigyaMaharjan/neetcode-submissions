class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1Count = {}
        for c in s1:
            s1Count[c] = s1Count.get(c, 0) + 1
        
        k = len(s1)

        for i in range(len(s2) - k + 1):
            window = {}

            for j in range(i, i + k):
                window[s2[j]] = window.get(s2[j], 0) + 1

            if window == s1Count:
                return True
        
        return False
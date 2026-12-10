class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        left, right = 0, len(s1) - 1
        cnts_s1, cnts_s2 = dict(), dict()
        for char1 in s1:
            cnts_s1[char1] = cnts_s1.get(char1, 0) + 1
        for i in range(left, right + 1):
            cnts_s2[s2[i]] = cnts_s2.get(s2[i], 0) + 1

        while right < len(s2) - 1:
            if cnts_s1 == cnts_s2:
                return True

            cnts_s2[s2[left]] -= 1
            if cnts_s2[s2[left]] == 0:
                del cnts_s2[s2[left]]
            cnts_s2[s2[right + 1]] = cnts_s2.get(s2[right + 1], 0) + 1
            left += 1
            right += 1
        
        return cnts_s1 == cnts_s2

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
            
        left, right = 0, 0
        cnts = defaultdict(int)
        cnts[s[left]] += 1

        result = 1
        while right < len(s) - 1:
            if cnts[s[right + 1]] < 1:
                cnts[s[right + 1]] += 1
                right += 1
            else:
                cnts[s[left]] -= 1
                left += 1
            result = max(result, right - left + 1)
        
        return result
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        cnts = {elem: 0 for elem in set(s)}

        left, right = 0, 0
        cnts[s[left]] += 1
        result = 1
        while right < len(s) - 1:
            max_cnt = max(max(cnts.values()), cnts[s[right + 1]] + 1)
            if (right + 1) - left + 1 - max_cnt <= k:
                cnts[s[right + 1]] += 1
                right += 1
            else:
                cnts[s[left]] -= 1
                left += 1
            
            result = max(result, right - left + 1)
            # print(left, right, max_cnt)
        return result
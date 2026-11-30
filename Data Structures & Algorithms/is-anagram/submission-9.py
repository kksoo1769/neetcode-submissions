from collections import defaultdict


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        cnt_s, cnt_t = dict(), dict()
        for i in range(len(s)):
            cnt_s[s[i]] = 1 + cnt_s.get(s[i], 0)
            cnt_t[t[i]] = 1 + cnt_t.get(t[i], 0)
        
        return cnt_s == cnt_t

        # s_char_to_nums, t_char_to_nums = defaultdict(int), defaultdict(int)
        # for s_char, t_char in zip(s, t):
        #     s_char_to_nums[s_char] += 1
        #     t_char_to_nums[t_char] += 1

        # s_char_to_nums = dict(sorted(s_char_to_nums.items()))
        # t_char_to_nums = dict(sorted(t_char_to_nums.items()))

        # for s_char, t_char in zip(s_char_to_nums, t_char_to_nums):
        #     if s_char != t_char or s_char_to_nums[s_char] != t_char_to_nums[t_char]:
        #         return False
        # return True
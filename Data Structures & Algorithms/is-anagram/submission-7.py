from collections import defaultdict


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        s_char_to_nums, t_char_to_nums = defaultdict(int), defaultdict(int)
        for s_char in s:
            s_char_to_nums[s_char] += 1
        for t_char in t:
            t_char_to_nums[t_char] += 1

        s_char_to_nums = dict(sorted(s_char_to_nums.items()))
        t_char_to_nums = dict(sorted(t_char_to_nums.items()))

        for s_char, t_char in zip(s_char_to_nums, t_char_to_nums):
            if s_char != t_char or s_char_to_nums[s_char] != t_char_to_nums[t_char]:
                return False
        return True
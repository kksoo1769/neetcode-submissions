class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)
        for s in strs:
            cnt = [0] * 26
            for char in s:
                cnt[ord(char) - ord('a')] += 1
            result[tuple(cnt)].append(s)

        return list(result.values())
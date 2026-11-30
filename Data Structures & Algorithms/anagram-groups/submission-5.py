class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        prev_map = dict()
        for s in strs:
            sorted_str = "".join(sorted(s))
            if sorted_str in prev_map:
                prev_map[sorted_str].append(s)
                continue
            prev_map[sorted_str] = [s]
        
        return [[v for v in vals] for key, vals in prev_map.items()]
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = defaultdict(int)
        for n in nums:
            freqs[n] += 1
        
        freqs = dict(sorted(freqs.items(), key=lambda x: x[1], reverse=True)[:k])
        return list(freqs.keys())
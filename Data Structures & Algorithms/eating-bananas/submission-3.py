class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        result = 0
        while left <= right:
            k = (left + right) // 2
            cnt = sum((pile + k - 1) // k for pile in piles)
            if cnt > h:
                left = k + 1
            else:
                result = k
                right = k - 1
        
        return result
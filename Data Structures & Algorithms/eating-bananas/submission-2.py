class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        result = 0
        while left <= right:
            mid = (left + right) // 2
            cnt = sum((pile + mid - 1) // mid for pile in piles)
            if cnt > h:
                left = mid + 1
            elif cnt <= h:
                result = mid
                right = mid - 1
        
        return result
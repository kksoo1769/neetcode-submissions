class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)

        left, right = 0, n - 1
        thresh = n - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[mid + 1]:
                thresh = mid
                break
            elif nums[mid] < nums[right]:
                right = mid
            else:
                left = mid + 1
        
        # 왼쪽 배열에서 찾기
        left, right = 0, thresh
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        # 오른쪽 배열에서 찾기
        left, right = thresh + 1, n - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
            
        return -1
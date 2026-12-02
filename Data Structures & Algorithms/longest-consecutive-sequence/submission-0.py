class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        length = len(nums)
        nums.sort()  # [2, 3, 4, 4, 5, 10, 20], [0, 1, 1, 2, 3, 4, 5, 6]
        
        dp = [1 for _ in range(length)]  # dp[i]: 인덱스 i의 요소를 마지막으로 하는 가장 긴 연속 시퀀스의 길이
        for i in range(1, length):
            if nums[i] == nums[i - 1] + 1:
                dp[i] = dp[i - 1] + 1
            if nums[i] == nums[i - 1]:
                dp[i] = dp[i - 1]
            
        
        return max(dp)
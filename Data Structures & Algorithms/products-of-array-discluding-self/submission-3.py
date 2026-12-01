class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        length = len(nums)
        prefix_prods, suffix_prods = [1 for _ in range(length)], [1 for _ in range(length)]

        for i in range(1, length):
            prefix_prods[i] = prefix_prods[i - 1] * nums[i - 1]

        for i in range(length - 2, -1, -1):
            suffix_prods[i] = suffix_prods[i + 1] * nums[i + 1]

        for i in range(length):
            result.append(prefix_prods[i] * suffix_prods[i])

        return result
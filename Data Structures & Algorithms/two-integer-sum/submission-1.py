# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         prev_map = dict() # val: idx
#         for i, n in enumerate(nums):
#             diff = target - n
#             if diff in pre
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}  # val -> index

        for i, n in enumerate(nums):
            diff = target - n
            if diff in prevMap:
                return [prevMap[diff], i]
            prevMap[n] = i
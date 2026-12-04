class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        seen = set()
        result = []
        for l in range(len(nums) - 2):
            if nums[l] > 0:
                break
            m, r = l + 1, len(nums) - 1
            target = -nums[l]

            while m < r:
                left, mid, right = nums[l], nums[m], nums[r]
                if mid + right < target:
                    m += 1
                elif mid + right > target:
                    r -= 1
                else:
                    if (left, mid, right) not in seen:
                        result.append([left, mid, right])
                        seen.add((left, mid, right))
                    m += 1
                    r -= 1 
        print(nums)
        return result
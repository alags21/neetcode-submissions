class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevs = {}
        for n in range(len(nums)):
            if (target - nums[n]) in prevs:
                return [prevs[target - nums[n]], n]
            else:
                prevs[nums[n]] = n

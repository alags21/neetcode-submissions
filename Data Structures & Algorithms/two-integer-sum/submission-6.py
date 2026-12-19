class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevs = {}
        for n in range(len(nums)):
            comp = target - nums[n]
            if comp in prevs:
                return [prevs[comp], n]
            else:
                prevs[nums[n]] = n

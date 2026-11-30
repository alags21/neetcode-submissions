class Solution:
    def rob(self, nums: List[int]) -> int:
        # we can do 2 splits
        # 1st to second to last
        # 2nd to last

        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])

        pick_first = nums[:-1]
        pick_last = nums[1:]
        print(pick_first, pick_last)

        dp1 = [0] * len(pick_first)
        dp2 = [0] * len(pick_last)
        dp1[0] = pick_first[0]
        dp2[0] = pick_last[0]
        dp1[1] = max(dp1[0], pick_first[1])
        dp2[1] = max(dp2[0], pick_last[1])
        ans = 0
        for i in range(2, len(pick_first)):
            dp1[i] = max(dp1[i-1], dp1[i-2] + pick_first[i])
            dp2[i] = max(dp2[i-1], dp2[i-2] + pick_last[i])

        return max(dp1[-1], dp2[-1])

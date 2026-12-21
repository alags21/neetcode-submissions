class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # want to use prefix suffix here instead of recomputing each time
        # have 2 lists, fill one front to back, reverse the other one
        # keep multiplying the current position by the previous position

        prefix = deque([nums[0]])
        suffix = deque([nums[-1]])

        j = len(nums) - 2
        for i in range(1, len(nums)):
            prefix.append(nums[i] * prefix[i-1])
            suffix.appendleft(nums[j] * suffix[0])
        
            j -= 1
        
        res = []
        res.append(suffix[1])
        for x in range(1, len(prefix)-1):
            res.append(prefix[x-1] * suffix[x+1])

        res.append(prefix[-2])
        return res

            
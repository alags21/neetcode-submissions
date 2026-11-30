class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # we are given an unsorted list of integers, want to find the one integer that is repeated
        # we can iterate through each item and add each unique number to a set
        # if a duplicate is found, return that number
        # found = set()
        # for n in nums:
        #     if n in found:
        #         return n
        #     else:
        #         found.add(n)

        # we can also use floyds cycle detection to have O(1) space complexity and remove the overhead from the set
        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow

        
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # we are given an unsorted list of integers, want to find the one integer that is repeated
        # we can iterate through each item and add each unique number to a set
        # if a duplicate is found, return that number
        found = set()
        for n in nums:
            if n in found:
                return n
            else:
                found.add(n)
                

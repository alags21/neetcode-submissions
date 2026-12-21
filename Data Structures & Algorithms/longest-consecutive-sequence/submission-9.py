class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # 2 passes, build a set of all the numbers
        # second pass, go number by number in array
        # go until u cant go back anymore, then build the sequence and update the max
        # go until the set is empty, every time a number is counted delete it

        numset = set(nums)
        
        maxl = 0
        for i in numset:
            if i - 1 not in numset:
                curr = i
                currlen = 1
                while curr+1 in numset:
                    curr = curr + 1
                    currlen += 1
        
                maxl = max(maxl, currlen)
        return maxl
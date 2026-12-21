class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # two pointers, go while l < r
        l = 0
        r = len(numbers)-1

        while l < r:
            currsum = numbers[l] + numbers[r]
            # if currsum < target, move left pointer up
            # if currsum > target move right pointer down
            if currsum < target:
                l += 1
            elif currsum > target:
                r -= 1
            else:
                return [l+1, r+1]
            
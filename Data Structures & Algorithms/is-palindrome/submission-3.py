class Solution:
    def isPalindrome(self, s: str) -> bool:
        # use two pointer approahc - one from back one from front


        slwr = s.lower()
        final = ""
        for c in slwr:
            if c.isalnum():
                final += c

        i = 0
        j = len(final)-1

        while i<j:
            if final[i] == final[j]:
                i += 1
                j -= 1
                continue
            else:
                return False

        return True
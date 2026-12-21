class Solution:
    def isPalindrome(self, s: str) -> bool:
        # use two pointer approahc - one from back one from front
        i = 0
        j = len(s)-1

        while i<j:
            while not (s[i].isalnum()) and i < j:
                i += 1
            
            while not (s[j].isalnum()) and i < j:
                j -= 1

            if s[i].lower() == s[j].lower():
                i += 1
                j -= 1
                continue
            else:
                return False

        return True
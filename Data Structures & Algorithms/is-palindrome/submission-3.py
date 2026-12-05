class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1

        while l < r:
            # This might happen multiple times
            while not s[l].isalnum() and l < r:
                l = l+1
            while not s[r].isalnum() and r > l:
                r = r-1
            if s[l].lower() != s[r].lower():
                return False
            else:
                l = l+1
                r = r-1
        return True

        
        
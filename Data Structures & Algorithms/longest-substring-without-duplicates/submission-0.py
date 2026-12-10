class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0
        longest = 0

        substring = set()
        for R in range(len(s)):
            while s[R] in substring: # bas
                substring.remove(s[L])
                L += 1 # move L forward UNTIL IT REACHES R
                # it kind of means
                # if s[R] is detected, move L one by one, deleting
                # the trash as we go
            substring.add(s[R])
            longest = max(longest, R - L + 1)
            

        return longest

        
        
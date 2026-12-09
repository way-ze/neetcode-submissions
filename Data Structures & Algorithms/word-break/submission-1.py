class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        """
        Idea:
        I see we just need to return a boolean if the whole of s can be
        segmented into words in wordDict.

        We will use top-down recursion as a naive approach: f we're at s[i], can 
        the rest of the string s[i:] be segmented into words in worddict?

        dfs(i) should return a boolean whether s[i:] is a valid word in worddict
        or not

        This would have runtime (let n = len(s) and m = len(wordDict))
        O(m^n) (m words, n recursions!)

        Optimal one is O(n * m*k) where k is the max length of a word in a
        worddict. The problem was startswith which does O(k) comparisons 
        """
        n = len(s)
        memo = {}

        def dfs(i):
            
            if i in memo:
                return memo[i]

            if i == n: # we've successfully reached the end
                return True

            # check if a word in the dict is in the beginning of the string
            # then advance forward that many chars of the chosen word and run
            # dfs on those.
            for w in wordDict:
                if s.startswith(w, i):
                    memo[i] = dfs(i+len(w))
                    if memo[i]: # prevent early exiting!!!!
                        return memo[i]
            # we found none -> this path is invalid
            memo[i] = False
            return False

        return dfs(0)


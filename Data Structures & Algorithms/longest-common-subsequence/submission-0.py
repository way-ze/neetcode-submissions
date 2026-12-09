class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        """
        Idea: top down recursion via dfs as naive solution
        Starting from text1[i], text2[j], what is the length of the LCS
        between the remainder of the strings text[i:], text[j:].
        
        dfs should take in i, j (indexes of substrings starting with i for
        text1 and j for text2 respectively) and output the length of the LCS.

        Naive takes O(2^(n+m)) time as we need to make a choice whether to take
        each character in n and each character in m. Space is O(n+m) for the
        recursion stack 

        Using a memo saves us time
        """
        memo = {}
        m = len(text1)
        n = len(text2)

        def dfs(i: int, j: int) -> int:
            # base case
            if i == m: # reached end of text1
                # no possible LCS between rest of text2 and nothing
                return 0 
            
            if j == n: # reached end of text2
                return 0

            if (i, j) in memo:
                return memo[(i, j)]

            # iterate
            if text1[i] == text2[j]:
                # found a matched char to add to our best LCS length Can
                # advance both i and j pointers, hence why we move diagonally
                # downwards
                memo[(i, j)] = dfs(i+1, j+1) + 1
                return memo[(i, j)]
            else:
                # we didn't match. Need to either move i or j forward instead
                # We don't increment the best LCS length. We check instead for
                # the max of the next guys
                memo[(i, j)] = max(dfs(i, j+1), dfs(i+1, j))
                return memo[(i, j)]

        return dfs(0, 0)
        
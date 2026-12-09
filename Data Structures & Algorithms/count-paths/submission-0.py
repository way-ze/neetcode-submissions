class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        """
        Can do bottom up or top-down since we need to visit all spots anyway

        Idea:
        If we're currently at grid[r][c], find the number of unique paths that
        can be taken from (r, c) to (m-1, n-1), where r and c are row and column
        respectively

        Ansatz: let's do top down recursive dfs. dfs takes in the dimensions r
        and c and outputs the number of possible paths to (m-1, n-1)

        Runtime (naive)
        - time: O(2^(n + m)): at every square, we choose either to go down or
        to go right.
        - space: O(n*m) for the grid, O(n+m) for the recursion stack

        We can improve this with a memo:
        
        """
        
        grid_memo = {} # memo used

        def dfs(r: int, c: int) -> int:
            if r >= m or c >= n: # out of bounds
                return 0 # no valid paths

            if r == m - 1 and c == n - 1: # reached corner
                return 1 # there's trivially one apth
            
            if (r, c) in grid_memo:
                return grid_memo[(r, c)]

            # we can only go down or right
            down = dfs(r+1, c)
            right = dfs(r, c+1)
            grid_memo[(r, c)] = down+right

            return grid_memo[(r, c)]
        return dfs(0,0)
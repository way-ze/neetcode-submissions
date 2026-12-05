from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        if not grid:
            return islands
        
        rows = len(grid)
        cols = len(grid[0])

        # Visited should contain tuples of x,y coordinates
        # where (0,0) is the top left corner
        # and the positive x direction is right
        # and the positive y direction is down

        visited = set()

        def bfs(r, c):
            Q = deque()
            Q.append((r, c))
            visited.add((r, c))
            directions = [
                [-1, 0], # up
                [1, 0], # down
                [0, -1], # left
                [0, 1] # right
            ]

            while Q:
                x, y = Q.popleft()
                for dx, dy in directions:
                    xdx, ydy = x + dx, y + dy
                    
                    if (
                        xdx in range(rows) and # remember you have negative directions
                        ydy in range(cols) and # therefore xdx and ydy can be zero
                        grid[xdx][ydy] == "1" and
                        (xdx, ydy) not in visited
                    ):
                        Q.append((xdx, ydy))
                        visited.add((xdx, ydy))
            return

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1" and (row, col) not in visited:
                    visited.add((row, col))
                    # we ripple out bfs style until we reach the end of the island
                    bfs(row, col)
                    islands += 1
        return islands
from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        if not grid:
            return maxArea
        
        rows = len(grid)
        cols = len(grid[0])
        
        # Can do away with visited by just setting it to 0 whenever we visit.
        # visited = set()

        def bfs(r: int, c: int) -> int:
            """
            once bfs has finished running over the whole candidate island
            we should output the area
            """
            area = 1 # we're guaranteed to be at least 1 here
            Q = deque()
            Q.append((r, c))
            grid[r][c] = 0
            # visited.add((r, c))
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
                        xdx in range(rows) and
                        ydy in range(cols) and
                        grid[xdx][ydy] == 1
                        # (xdx, ydy) not in visited
                    ):
                        Q.append((xdx, ydy))
                        grid[xdx][ydy] = 0
                        # visited.add((xdx, ydy))
                        area += 1
                
            return area


        for r_idx in range(rows):
            for c_idx in range(cols):
                # check if we're on land and we haven't visited the place yet
                if grid[r_idx][c_idx] == 1:
                    grid[r_idx][c_idx] = 0
                    # visited.add((r_idx, c_idx))
                    area = bfs(r_idx, c_idx) # bfs should get the area of current island
                    maxArea = max(area, maxArea)
        return maxArea
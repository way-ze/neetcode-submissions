from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # check if the grid is empty
        if not grid:
            return 0
        
        # get rows and columns
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        islands = 0

        def bfs(x: int, y: int):
            q = deque()
            visited.add((x, y))
            q.append((x, y))

            while q:
                row, col = q.popleft()
                # make directions
                # down a row
                # up a row
                # left a col
                # right a col
                directions = [
                    [1, 0],
                    [-1, 0],
                    [0, 1],
                    [0,-1]
                ]
                for dx, dy in directions:
                    row_d, col_d = row+dx, col+dy
                    # check if we are in bounds for rows and cols
                    # and that we're still on land
                    # and that node isn't visited already
                    if (
                        row_d in range(rows) and
                        col_d in range(cols) and
                        grid[row_d][col_d] == "1" and
                        (row_d, col_d) not in visited
                    ):
                        q.append((row_d, col_d))
                        visited.add((row_d, col_d))


        for x in range(rows):
            for y in range(cols):
                # check if we're on land and we haven't visited yet
                if grid[x][y] == "1" and (x, y) not in visited:
                    bfs(x, y)
                    islands += 1
        return islands
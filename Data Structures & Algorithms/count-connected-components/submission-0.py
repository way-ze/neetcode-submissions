from collections import deque

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # step 1: build adjacency list
        # step 2: we start at any node and we bfs to the end of the component
        # step 3: increment number of connected components by 1
        # step 3.5: we'd need a visited set

        adj = {i: [] for i in range(n)}
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a) # may not need this bit

        visited = set()
        components = 0
        
        def bfs(node: int):
            queue = deque()
            queue.append(node)
            # visited.add(node)

            while queue:
                # print(queue)
                current = queue.popleft()
                visited.add(current)
                for nb in adj[current]:
                    if nb not in visited:
                        queue.append(nb)
        
        
        for i in range(n):
            if i not in visited:
                bfs(i) # bfs tbd
                components += 1

        return components


        
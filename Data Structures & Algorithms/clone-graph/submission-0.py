"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        """
        What do I notice:
            - 1 is the first node
            - all nodes are unique
            - nodes are sorted by definition
            - graph is undirected! so if node1 has node2 in the neighbours,
            then node2 has node1 in the neighbours
            -> this would imply a cycle, so we'd need to have some visited set... again.
            -> the constraints clearly say that there are no duplicate edges and no self-loops
            - I believe we should use dfs
        """
        visited = {}
        def dfs(n: Optional['Node']):
            if not n:
                return None
            
            # inputs old and returns new whilst dfsing its neighbours?
            new_node = Node(val = n.val) # careful, we are referring to the original nbs
            new_node.neighbors = []
            visited[n.val] = new_node
            for nb in n.neighbors:
                if nb.val not in visited:
                    new_node.neighbors.append(dfs(nb))
                else:
                    # if visited, look in hash map
                    new_node.neighbors.append(visited[nb.val])
            return new_node

        return dfs(node)
        
        
from typing import Optional, List, Tuple


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ============================================================
# EXERCISE 1 (Task A): Total Tree Sum
# Flow: UP only | Return type: int
# ============================================================
def tree_sum(root: Optional[TreeNode]) -> int:
    """
    Return the sum of all node values in the tree.
    """
    # TODO: implement recursive DFS
    def dfs(node: Optional[TreeNode]):
        if not node:
            return 0 
        else:
            nodesum = dfs(node.left) + dfs(node.right) + node.val
            return nodesum # returns values up
    
    treesum = dfs(root)
    return treesum


# ============================================================
# EXERCISE 2 (Task B): Collect Root-to-Leaf Paths
# Flow: DOWN only + side effect | Inner dfs return type: None
# ============================================================
def root_to_leaf_paths(root: Optional[TreeNode]) -> List[List[int]]:
    """
    Return a list of all root-to-leaf paths (each path is a list of ints).
    Example: [[4, 2, 1], [4, 2, 3], [4, 6, 8]]

    """
    paths = []

    def dfs(node: Optional[TreeNode], current_path: List[int]) -> None:
        # TODO: implement recursive DFS
        if not node: 
            return # no need to update anything
        else:
            new_path = current_path + [node.val]
            # NOT The same as current_path.append(node.val) as this would modify current_path in_place
            
            # Check if node is a leaf:
            if not node.left and not node.right:
                # then we are at the end of a path
                paths.append(new_path)
            else:
                # pass DOWN to children
                dfs(node.left, new_path)
                dfs(node.right, new_path)

    dfs(root, [])
    return paths


# ============================================================
# EXERCISE 3: All Even Tree
# Flow: UP only | Return type: bool
# ============================================================
def all_even(root: Optional[TreeNode]) -> bool:
    """
    Return True if EVERY node in the tree has an even value, else False.
    Base case hint: Think carefully—if you step past a leaf into None,
    should None return True or False so it doesn't ruin `and`?
    """
    # TODO: implement recursive DFS
    def dfs(node: Optional[TreeNode]) -> bool:
        if node is None:
            return True
        else:
            isValEven = (node.val % 2 == 0)
            return dfs(node.left) and dfs(node.right) and isValEven 
    
    return dfs(root)


# ============================================================
# EXERCISE 4: Weighted Depth Sum
# Flow: DOWN (depth) + UP (sum) | Return type: int
# ============================================================
def weighted_depth_sum(root: Optional[TreeNode]) -> int:
    """
    Every node contributes (node.val * depth) to the total sum,
    where the root is at depth 1, its children are at depth 2, etc.
    """
    def dfs(node: Optional[TreeNode], depth: int) -> int:
        # TODO: implement recursive DFS
        if node is None:
            return 0 # sum is null, who cares about depth
        else:
            currsum = depth * node.val + dfs(node.left, depth+1) + dfs(node.right, depth+1)
        return currsum

    return dfs(root, 1)


# ============================================================
# EXERCISE 5: Min and Max in One Pass
# Flow: UP only | Return type: Tuple[float, float]
# ============================================================
def min_and_max(root: TreeNode) -> Tuple[int, int]:
    """
    Assume the tree has at least 1 node.
    Return (min_val, max_val) of the entire tree in ONE DFS pass,
    WITHOUT using any outside/global variables.
    """
    def dfs(node: Optional[TreeNode]) -> Tuple[float, float]:
        # TODO: implement recursive DFS
        if node is None:
            return float('inf'), float('-inf') # have the worst cases of lo and high
        else:
            lo_l, hi_l = dfs(node.left)
            lo_r, hi_r = dfs(node.right)
            lo_curr = min(lo_l, lo_r, node.val)
            hi_curr = max(hi_r, hi_l, node.val)
            return lo_curr, hi_curr
    lo, hi = dfs(root)
    return int(lo), int(hi)


# ============================================================
# TEST CASES
# ============================================================
if __name__ == "__main__":
    # Tree 1:
    #        4
    #       / \
    #      2   6
    #     / \   \
    #    1   3   8
    tree1 = TreeNode(
        4,
        TreeNode(2, TreeNode(1), TreeNode(3)),
        TreeNode(6, None, TreeNode(8)),
    )

    # Tree 2 (all even):
    #        4
    #       / \
    #      2   6
    #           \
    #            8
    tree2 = TreeNode(
        4,
        TreeNode(2),
        TreeNode(6, None, TreeNode(8)),
    )

    # Single node tree:
    single = TreeNode(5)

    # --- Test 1: tree_sum ---
    assert tree_sum(tree1) == 24, f"Got {tree_sum(tree1)}"
    assert tree_sum(single) == 5, f"Got {tree_sum(single)}"
    assert tree_sum(None) == 0, f"Got {tree_sum(None)}"
    print("Exercise 1 (tree_sum) PASSED!")

    # --- Test 2: root_to_leaf_paths ---
    assert root_to_leaf_paths(tree1) == [[4, 2, 1], [4, 2, 3], [4, 6, 8]]
    assert root_to_leaf_paths(single) == [[5]]
    assert root_to_leaf_paths(None) == []
    print("Exercise 2 (root_to_leaf_paths) PASSED!")

    # --- Test 3: all_even ---
    assert all_even(tree1) is False
    assert all_even(tree2) is True
    assert all_even(None) is True
    print("Exercise 3 (all_even) PASSED!")

    # --- Test 4: weighted_depth_sum ---
    # tree1: 4*1 + (2*2 + 6*2) + (1*3 + 3*3 + 8*3) = 4 + 16 + 36 = 56
    assert weighted_depth_sum(tree1) == 56
    # tree2: 4*1 + (2*2 + 6*2) + 8*3 = 4 + 16 + 24 = 44
    assert weighted_depth_sum(tree2) == 44
    assert weighted_depth_sum(None) == 0
    print("Exercise 4 (weighted_depth_sum) PASSED!")

    # --- Test 5: min_and_max ---
    assert min_and_max(tree1) == (1, 8)
    assert min_and_max(tree2) == (2, 8)
    assert min_and_max(single) == (5, 5)
    print("Exercise 5 (min_and_max) PASSED!")

from typing import Optional, List, Tuple


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ============================================================
# EXERCISE 1: Count Divisible by Depth
# ============================================================
def count_divisible_by_depth(root: Optional[TreeNode]) -> int:
    """
    Return the *number* of nodes whose value is cleanly divisible by their depth.
    The root is at depth 1, its children are at depth 2, and so on.
    """
    def dfs(node: Optional[TreeNode], depth: int) -> int:
        # TODO: implement recursive DFS
        if not node:
            return 0
        
        else:
            num_clean_divisions = dfs(node.left, depth+1) + dfs(node.right, depth+1)
            if node.val % depth == 0:
                num_clean_divisions += 1
            return num_clean_divisions
        
    return dfs(root, 1)



# ============================================================
# EXERCISE 2: Strictly Increasing Downward
# ============================================================
def is_strictly_increasing_downward(root: Optional[TreeNode]) -> bool:
    """
    Return True if every child node in the tree has a value strictly greater
    than its immediate parent's value.
    An empty tree or a single-node tree should return True.
    """
    # This one is not very efficient
    # def dfs(node: Optional[TreeNode]) -> bool:
    #     # TODO: implement recursive DFS
    #     if not node:
    #         return True # don't ruin and loop
    #     else:
    #         # Better to check condition first
    #         if node.left:
    #             if node.val >= node.left.val:
    #                 return False
    #         if node.right:
    #             if node.val >= node.right.val:
    #                 return False
    #         childrenOK = dfs(node.left) and dfs(node.right)
    #         return childrenOK
    # return dfs(root)
    
    # Don't forget to pass down!!!!!
    # Actually it's better to have the parent have its value
    # otherwise we have this awkward parent node problem once we're at the top
    def dfs(node: Optional[TreeNode], parent_val: float) -> bool:
        if not node:
            return True
        else:
            if parent_val >= node.val:
                return False
            else:
                return dfs(node.left, node.val) and dfs(node.right, node.val)

    return dfs(root, float('-inf'))


# ============================================================
# EXERCISE 3: Count Dominant Nodes
# ============================================================
def count_dominant_nodes(root: Optional[TreeNode]) -> int:
    """
    A node is considered "dominant" if its value is strictly greater than the
    sum of all values in its left and right subtrees combined.
    (A leaf has a subtree sum of 0, so a leaf is dominant if its value > 0.)

    Return the total number of dominant nodes in the tree without using any
    outside/global variables.

    Complexity analysis:
    - Time: O(n) since we perform DFS n times, each DFS call takes a constant number of operations
    - Space: We are stacking up memory in the recursion call! So depends how much is left in the stack
    best case O(logn) for a balanced tree, worst case O(n) if we have a "vine"
    """

    def dfs(node: Optional[TreeNode]):
        """
        dfs should sum all the children
        as well as the number of dominant nodes in a tuple
        (sum, number of dom nodes)
        """
        # base case
        if not node:
            return 0, 0
        else:
            left_sum, left_domnodes = dfs(node.left)
            right_sum, right_domnodes = dfs(node.right)
            children_sum = left_sum + right_sum
            is_domnode = 1 if children_sum < node.val else 0

            total_sum = children_sum + node.val
            total_domnodes = left_domnodes + right_domnodes + is_domnode
            
        return total_sum, total_domnodes
    _, domnodes = dfs(root)
    return domnodes


# ============================================================
# EXERCISE 4: Deepest Odd-Valued Node
# ============================================================
def deepest_odd_depth(root: Optional[TreeNode]) -> int:
    """
    Return the maximum depth of any node in the tree that has an odd value.
    The root is at depth 1.
    If the tree is empty or contains no odd-valued nodes, return 0.

    Complexity:
    - Space: O(logn) best case, O(n) worst
    - Time: O(n)
    """
    def dfs(node: Optional[TreeNode], curr_depth: int):
        # returns the biggest depth for an odd number
        if node is None:
            return 0 # guaranteed to be smaller since root is depth 1
        else:
            max_odd_depth = max(
                dfs(node.left, curr_depth+1),
                dfs(node.right, curr_depth+1)
            )
            if node.val % 2 == 1: # odd val
                # check if curr_depth is larger than its children's max odd depth
                max_odd_depth = max(max_odd_depth, curr_depth)

        return max_odd_depth

    return dfs(root, 1)


# ============================================================
# EXERCISE 5: Count Equal-Sum Subtrees
# ============================================================
def count_equal_sum_subtrees(root: Optional[TreeNode]) -> int:
    """
    Return the number of nodes in the tree whose left subtree sum equals its
    right subtree sum.
    An empty child has a subtree sum of 0 (so every leaf counts, since 0 == 0).

    Solve this in a single DFS pass without using any outside/global variables.
    """
    def dfs(node: Optional[TreeNode]):
        """
        to return (subtreesum, count_equal)
        """
        if not node:
            return 0, 0
        else:
            left_sum, left_count = dfs(node.left)
            right_sum, right_count = dfs(node.right)

            is_equal_sum = 1 if left_sum == right_sum else 0
            total_sum = left_sum + right_sum + node.val
            total_count = left_count + right_count + is_equal_sum
        return total_sum, total_count

    return dfs(root)[1]


# ============================================================
# EXERCISE 6: Longest Downward Same-Value Run
# ============================================================
def longest_downward_run(root: Optional[TreeNode]) -> int:
    """
    Return the length (number of nodes) of the longest downward path
    (parent -> child -> ...) where every consecutive node has the exact same value.
    The path can start and end at any node in the tree.
    An empty tree returns 0; a single-node tree returns 1.
    """
    best_run = 0
    def dfs(node: Optional[TreeNode], parent_val: int):
        # takes in current node and its parent value
        # and returns the best run length
        nonlocal best_run
        if not node:
            return 0
        else:
            current_run = max(
                1, # we've found one node at least.
                dfs(node.left, node.val),
                dfs(node.right, node.val)
            )
            if parent_val == node.val:
                current_run += 1
            else:
                # run has ended
                best_run = max(current_run, best_run) # save best run
                current_run = 1 # resets the current run
        return current_run
    dfs(root, 0)
    return best_run

#     pass


# ============================================================
# TEST CASES
# ============================================================
if __name__ == "__main__":
    # tree_a:
    #         10
    #        /  \
    #       4    6
    #      / \    \
    #     3   1    6
    tree_a = TreeNode(
        10,
        TreeNode(4, TreeNode(3), TreeNode(1)),
        TreeNode(6, None, TreeNode(6)),
    )

    # tree_b:
    #         1
    #        / \
    #       3   2
    #      / \   \
    #     4   7   5
    tree_b = TreeNode(
        1,
        TreeNode(3, TreeNode(4), TreeNode(7)),
        TreeNode(2, None, TreeNode(5)),
    )

    # tree_c:
    #         5
    #        / \
    #       5   2
    #      / \   \
    #     5   1   2
    #    /         \
    #   2           2
    #                \
    #                 2
    tree_c = TreeNode(
        5,
        TreeNode(5, TreeNode(5, TreeNode(2)), TreeNode(1)),
        TreeNode(2, None, TreeNode(2, None, TreeNode(2, None, TreeNode(2)))),
    )

    # tree_d:
    #         8
    #        / \
    #       4   4
    #      / \   \
    #     2   2   4
    tree_d = TreeNode(
        8,
        TreeNode(4, TreeNode(2), TreeNode(2)),
        TreeNode(4, None, TreeNode(4)),
    )

    # tree_e:
    #          0
    #        /   \
    #      -2    -3
    tree_e = TreeNode(0, TreeNode(-2), TreeNode(-3))

    single = TreeNode(7)

    # --- Test 1: count_divisible_by_depth ---
    assert count_divisible_by_depth(tree_a) == 5, f"Got {count_divisible_by_depth(tree_a)}"
    assert count_divisible_by_depth(tree_b) == 2, f"Got {count_divisible_by_depth(tree_b)}"
    assert count_divisible_by_depth(single) == 1, f"Got {count_divisible_by_depth(single)}"
    assert count_divisible_by_depth(None) == 0, f"Got {count_divisible_by_depth(None)}"
    print("Exercise 1 (count_divisible_by_depth) PASSED!")

    # --- Test 2: is_strictly_increasing_downward ---
    assert is_strictly_increasing_downward(tree_a) is False
    assert is_strictly_increasing_downward(tree_b) is True
    assert is_strictly_increasing_downward(tree_c) is False
    assert is_strictly_increasing_downward(single) is True
    assert is_strictly_increasing_downward(None) is True
    print("Exercise 2 (is_strictly_increasing_downward) PASSED!")

    # --- Test 3: count_dominant_nodes ---
    assert count_dominant_nodes(tree_a) == 3
    assert count_dominant_nodes(tree_e) == 1
    assert count_dominant_nodes(single) == 1
    assert count_dominant_nodes(None) == 0
    print("Exercise 3 (count_dominant_nodes) PASSED!")

    # --- Test 4: deepest_odd_depth ---
    assert deepest_odd_depth(tree_a) == 3
    assert deepest_odd_depth(tree_d) == 0
    assert deepest_odd_depth(tree_c) == 3
    assert deepest_odd_depth(single) == 1
    assert deepest_odd_depth(None) == 0
    print("Exercise 4 (deepest_odd_depth) PASSED!")

    # --- Test 5: count_equal_sum_subtrees ---
    assert count_equal_sum_subtrees(tree_a) == 3
    assert count_equal_sum_subtrees(tree_d) == 5
    assert count_equal_sum_subtrees(single) == 1
    assert count_equal_sum_subtrees(None) == 0
    print("Exercise 5 (count_equal_sum_subtrees) PASSED!")

    # --- Test 6: longest_downward_run ---
    assert longest_downward_run(tree_a) == 2
    assert longest_downward_run(tree_c) == 4
    assert longest_downward_run(single) == 1
    assert longest_downward_run(None) == 0
    print("Exercise 6 (longest_downward_run) PASSED!")

from collections import deque
from typing import Optional, List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ============================================================
# EXERCISE 1: First Multiple of k
# ============================================================
def first_multiple_of(root: Optional[TreeNode], k: int) -> Optional[int]:
    """
    Return the value of the SHALLOWEST node whose value is evenly divisible
    by k (node.val % k == 0). If multiple nodes on that same shallowest level
    qualify, return the leftmost one.
    If no node qualifies (or the tree is empty), return None.

    Idea: standard bfs and soon as node.val % k == 0 then return the value of this node
    This is valid since we're looking at the leftmost one.

    Complexity:
    - time: if n is the number of nodes in the tree, at worst case, all the nodes get pushed 
    onto the queue, and each popleft, append and check if % k == 0 are constant. Therefore, O(n)
    - space: Worst case, we're at the bottom of a balanced binary tree, which is n/2 values so O(n).
    Best case is O(1) in the "grapevine" case.
    """
    if not root:
        return None
    
    queue = deque()
    queue.append(root)
    
    while queue:
        current = queue.popleft()
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)

        if current.val % k == 0:
            return current.val
    return None


# ============================================================
# EXERCISE 2: Level Sums
# ============================================================
def level_sums(root: Optional[TreeNode]) -> List[int]:
    """
    Return a list where index i is the sum of all node values on level i
    (root is level 0). Return [] for an empty tree.
    Same time and space complexity as always despite the for loop
    """
    sums = []
    
    if not root:
        return sums

    queue = deque()
    queue.append(root)


    while queue:
        level_sum = 0
        level_size = len(queue) # snapshots the number of nodes on this level
        # level_size kinda acts like a barrier. The for loop doesn't actually
        # "iterate" over anything per se as this is just the normal BFS.
        # It just marks when the current level is over and when the next one starts
        for _ in range(level_size):
            current = queue.popleft()
            level_sum += current.val
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        
        sums.append(level_sum)

    return sums


# ============================================================
# EXERCISE 3: Deepest Level Sum
# ============================================================
def deepest_level_sum(root: Optional[TreeNode]) -> int:
    """
    Return the sum of all node values on the deepest (bottom-most) level
    of the tree. Return 0 for an empty tree.
    Idea: same as above except now we just store the last element.
    no need for the sums array
    """
    if not root:
        return 0

    queue = deque()
    queue.append(root)
    level_sum = 0

    while queue:
        level_sum = 0 # reset when on a new level
        level_size = len(queue) 
        for _ in range(level_size):
            current = queue.popleft()
            level_sum += current.val
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        
    return level_sum


# ============================================================
# EXERCISE 4: Largest Level Index
# ============================================================
def largest_level_index(root: Optional[TreeNode]) -> int:
    """
    Return the 0-based level index with the largest sum of node values.
    If there is a tie, return the SMALLEST (shallowest) level index.
    Return -1 if the tree is empty.
    """
    if not root:
        return -1

    queue = deque()
    queue.append(root)
    idx = 0 # at root
    best_idx = 0
    largest_sum = float('-inf')
    while queue:
        level_sum = 0
        level_size = len(queue)
        for _ in range(level_size):
            current = queue.popleft()
            level_sum += current.val
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        # reached end of level
        if level_sum > largest_sum:
            best_idx = idx
            largest_sum = level_sum
        idx += 1

    return best_idx


# ============================================================
# EXERCISE 5: Nodes at Distance d
# ============================================================
def nodes_at_distance(root: Optional[TreeNode], target_depth: int) -> List[int]:
    """
    Return a list of all node values at `target_depth` (left to right),
    where the root is at depth 0.
    If `target_depth` is negative or deeper than the tree, return [].
    """
    nodes_at_target = []
    
    if not root:
        return nodes_at_target
    
    queue = deque()
    queue.append(root)
    level_idx = 0
    while queue:
        level_size = len(queue)
        for _ in range(level_size):
            current = queue.popleft()
            if level_idx == target_depth:
                nodes_at_target.append(current.val)
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        # reached end of level
        if level_idx == target_depth:
            return nodes_at_target # early exit
        level_idx += 1

    return nodes_at_target


# ============================================================
# TEST CASES
# ============================================================
if __name__ == "__main__":
    # tree1:
    #        4            (L0: sum 4)
    #       / \
    #      2   6          (L1: sum 8)
    #     / \   \
    #    1   3   8        (L2: sum 12)
    tree1 = TreeNode(
        4,
        TreeNode(2, TreeNode(1), TreeNode(3)),
        TreeNode(6, None, TreeNode(8)),
    )

    # tree2 (mixed signs):
    #        10           (L0: sum 10)
    #       /  \
    #     -3    5         (L1: sum 2)
    #     /    / \
    #    2    4  -4       (L2: sum 2)
    tree2 = TreeNode(
        10,
        TreeNode(-3, TreeNode(2)),
        TreeNode(5, TreeNode(4), TreeNode(-4)),
    )

    # tree3 (all negative):
    #        -5           (L0: sum -5)
    #       /  \
    #     -2   -1         (L1: sum -3)
    #     /
    #   -10               (L2: sum -10)
    tree3 = TreeNode(
        -5,
        TreeNode(-2, TreeNode(-10)),
        TreeNode(-1),
    )

    # tree_tie (every level sums to 5):
    #         5           (L0: sum 5)
    #        / \
    #       2   3         (L1: sum 5)
    #      /
    #     5               (L2: sum 5)
    tree_tie = TreeNode(
        5,
        TreeNode(2, TreeNode(5)),
        TreeNode(3),
    )

    single = TreeNode(7)

    # --- Test 1: first_multiple_of ---
    assert first_multiple_of(tree1, 3) == 6, f"Got {first_multiple_of(tree1, 3)}"
    assert first_multiple_of(tree1, 2) == 4, f"Got {first_multiple_of(tree1, 2)}"
    assert first_multiple_of(tree1, 5) is None
    assert first_multiple_of(single, 7) == 7
    assert first_multiple_of(None, 2) is None
    print("Exercise 1 (first_multiple_of) PASSED!")

    # --- Test 2: level_sums ---
    assert level_sums(tree1) == [4, 8, 12], f"Got {level_sums(tree1)}"
    assert level_sums(tree2) == [10, 2, 2]
    assert level_sums(tree3) == [-5, -3, -10]
    assert level_sums(single) == [7]
    assert level_sums(None) == []
    print("Exercise 2 (level_sums) PASSED!")

    # --- Test 3: deepest_level_sum ---
    assert deepest_level_sum(tree1) == 12
    assert deepest_level_sum(tree2) == 2
    assert deepest_level_sum(tree3) == -10
    assert deepest_level_sum(single) == 7
    assert deepest_level_sum(None) == 0
    print("Exercise 3 (deepest_level_sum) PASSED!")

    # --- Test 4: largest_level_index ---
    assert largest_level_index(tree1) == 2
    assert largest_level_index(tree2) == 0
    assert largest_level_index(tree3) == 1
    assert largest_level_index(tree_tie) == 0
    assert largest_level_index(None) == -1
    print("Exercise 4 (largest_level_index) PASSED!")

    # --- Test 5: nodes_at_distance ---
    assert nodes_at_distance(tree1, 0) == [4]
    assert nodes_at_distance(tree1, 1) == [2, 6]
    assert nodes_at_distance(tree1, 2) == [1, 3, 8]
    assert nodes_at_distance(tree1, 5) == []
    assert nodes_at_distance(tree1, -1) == []
    assert nodes_at_distance(None, 0) == []
    print("Exercise 5 (nodes_at_distance) PASSED!")

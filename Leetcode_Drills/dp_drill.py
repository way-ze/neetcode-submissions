import math
from typing import List


# ============================================================
# EXERCISE 1: Minimum Jump Cost (1D Recursion -> Memo)
# ============================================================
def min_jump_cost(costs: List[int]) -> int:
    """
    You start at index 0 and want to reach the LAST index (`len(costs) - 1`).
    Each time you land on index `i` (including index 0 and the last index),
    you pay `costs[i]`. From index `i`, you can jump to `i + 1` or `i + 2`.
    Return the minimum total cost to reach the last index.

    Runtime (let n = len(costs))
    -   Time: O(n) because we're visiting all i = 0, ..., n-1. Each operation
    in the loops costs O(1), and looking up in the 
    """
    memo = {}

    def dfs(i: int):
        # don't reuse work!!
        if i in memo:
            return memo[i]
        if i == len(costs) - 1: # end
            return costs[i]
        elif i >= len(costs): # out of bounds
            return float('inf')
        else:
            memo[i] = costs[i] + min(dfs(i + 1), dfs(i + 2)) 
            return memo[i]
    return dfs(0)


# ============================================================
# EXERCISE 2: Subset Target Sum (0/1 Include/Exclude -> 2-Param Memo)
# State: `dfs(i, remaining)` = can nums[i:] sum to `remaining`?
# ============================================================
def can_reach_target_sum(nums: List[int], target: int) -> bool:
    """
    Given a list of positive integers `nums` and a non-negative `target`,
    return True if ANY subset of `nums` sums to `target` (each element
    can be used at most once), else False.

    """
    memo = {}

    def dfs(i: int, remaining: int) -> bool:
        # TODO: implement top-down DP
        pass

    return dfs(0, target)


# ============================================================
# EXERCISE 3: Blocked Grid Paths (2D Grid Counting -> Memo)
# # ============================================================
def count_grid_paths(grid: List[List[int]]) -> int:
    """
    Given an m x n grid where 0 = open cell and 1 = blocked obstacle,
    return the number of unique paths from top-left (0, 0) to
    bottom-right (m - 1, n - 1), moving ONLY right or down.
    """
    rows, cols = len(grid), len(grid[0])
    memo = {}

    def dfs(r: int, c: int) -> int:
        # TODO: implement top-down DP
        pass

    return dfs(0, 0)


# ============================================================
# EXERCISE 4: Minimum Cost Grid Path (2D Grid Optimization -> Memo)
# ============================================================
def min_path_sum(grid: List[List[int]]) -> int:
    """
    Given an m x n grid of non-negative integers, find a path from
    top-left (0, 0) to bottom-right (m - 1, n - 1) that minimizes
    the sum of all numbers along the path. You can only move right or down.
    """
    rows, cols = len(grid), len(grid[0])
    memo = {}

    def dfs(r: int, c: int):
        # TODO: implement top-down DP
        pass

    return dfs(0, 0)


# ============================================================
# EXERCISE 5: Min Deletions to Match (Two-String Alignment -> LCS Bridge!)
# ============================================================
def min_deletions_to_match(s1: str, s2: str) -> int:
    """
    Given two strings `s1` and `s2`, return the minimum number of single-character
    deletions (from either string) required to make them identical.
    Example: "sea" and "eat" -> 2 (delete 's' from "sea", delete 't' from "eat").
    """
    memo = {}

    def dfs(i: int, j: int) -> int:
        # TODO: implement top-down DP
        pass

    return dfs(0, 0)


# ============================================================
# TEST CASES
# ============================================================
if __name__ == "__main__":
    # --- Test 1: min_jump_cost ---
    assert min_jump_cost([1, 100, 1, 1, 100, 1]) == 4
    assert min_jump_cost([10, 15, 20]) == 30
    assert min_jump_cost([5]) == 5
    assert min_jump_cost([1] * 35) == 18  # hangs without memoization!
    print("Exercise 1 (min_jump_cost) PASSED!")

    # --- Test 2: can_reach_target_sum ---
    # assert can_reach_target_sum([3, 34, 4, 12, 5, 2], 9) is True
    # assert can_reach_target_sum([3, 34, 4, 12, 5, 2], 30) is False
    # assert can_reach_target_sum([1, 2, 3], 0) is True
    # assert can_reach_target_sum([2] * 30, 59) is False  # hangs without memoization!
    # print("Exercise 2 (can_reach_target_sum) PASSED!")

    # --- Test 3: count_grid_paths ---
    # assert count_grid_paths([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    # assert count_grid_paths([[0, 1], [1, 0]]) == 0
    # assert count_grid_paths([[0]]) == 1
    # assert count_grid_paths([[1, 0], [0, 0]]) == 0
    # assert count_grid_paths([[0] * 16 for _ in range(16)]) == math.comb(30, 15)  # hangs without memo!
    # print("Exercise 3 (count_grid_paths) PASSED!")

    # --- Test 4: min_path_sum ---
    # assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    # assert min_path_sum([[1, 2, 3], [4, 5, 6]]) == 12
    # assert min_path_sum([[5]]) == 5
    # assert min_path_sum([[1] * 20 for _ in range(20)]) == 39  # hangs without memo!
    # print("Exercise 4 (min_path_sum) PASSED!")

    # --- Test 5: min_deletions_to_match ---
    # assert min_deletions_to_match("sea", "eat") == 2
    # assert min_deletions_to_match("abc", "abc") == 0
    # assert min_deletions_to_match("abc", "") == 3
    # assert min_deletions_to_match("abcde", "ace") == 2
    # assert min_deletions_to_match("a" * 20, "b" * 20) == 40  # hangs without memo!
    # print("Exercise 5 (min_deletions_to_match) PASSED!")

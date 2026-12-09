from collections import deque
from typing import List


# ============================================================
# EXERCISE 1: Enumerate All Substrings
# ============================================================
def all_substrings(s: str) -> List[str]:
    """
    Return a list of all non-empty contiguous substrings of `s`,
    ordered by starting index first, then ending index.
    Example: "abc" -> ["a", "ab", "abc", "b", "bc", "c"]

    Runtime:
    - Space:
    - Time: first for loop happes n times; second for loop takes
    """
    n = len(s)
    substrings = []
    for i in range(n):
        for j in range(i+1, n+1): 
            # j has to depend on i. otherwise we get e.g. s[2:1] = ''
            # s[i:j] includes i but does not include j. Similar to range.
            substrings.append(s[i:j])
    return substrings


# ============================================================
# EXERCISE 2: Binary Search — First Index >= Target
# ============================================================
def first_at_least(nums: List[int], target: int) -> int:
    """
    Given a sorted list `nums` (which may contain duplicates), return the
    SMALLEST index `i` such that `nums[i] >= target`.
    If no element is >= target, return -1.
    """
    L = 0
    R = len(nums)

    while L <= R:

    return 0


# ============================================================
# EXERCISE 3: Monotonic Stack — Next Greater Value
# ============================================================
def next_greater_values(nums: List[int]) -> List[int]:
    """
    For each position `i`, find the first value strictly greater than `nums[i]`
    to its right. If none exists, put -1 at index `i`.
    Example: [2, 1, 5, 3, 6] -> [5, 5, 6, 6, -1]
    """
    # TODO: implement monotonic stack
    pass


# ============================================================
# EXERCISE 4: Two Pointers — Count Unique Pairs
# ============================================================
def count_unique_pairs(nums: List[int], target: int) -> int:
    """
    Return the number of UNIQUE value pairs (a, b) in `nums` that sum to `target`.
    Example: nums = [1, 5, 1, 5, 3, 3], target = 6 -> 2 (pairs (1, 5) and (3, 3))
    """
    # TODO: implement sorted two-pointer pair count
    pass


# ============================================================
# EXERCISE 5: Intervals — Merge Overlapping Ranges
# ============================================================
def merge_ranges(ranges: List[List[int]]) -> List[List[int]]:
    """
    Given a list of `[start, end]` intervals in any order, merge all overlapping
    intervals (touching endpoints like [1, 3] and [3, 5] DO overlap) and return
    the merged list sorted by start time.

    """
    # TODO: implement interval merge
    pass


# ============================================================
# EXERCISE 6: Kahn's Topological Sort — Task Feasibility
# ============================================================
def can_complete_tasks(num_tasks: int, deps: List[List[int]]) -> bool:
    """
    There are `num_tasks` labeled `0` to `num_tasks - 1`.
    Each pair `[task, prereq]` in `deps` means `prereq` must be finished before `task`.
    Return True if all tasks can be completed, or False if there is a dependency cycle.
    """
    # TODO: implement Kahn's algorithm
    pass


# ============================================================
# TEST CASES
# ============================================================
if __name__ == "__main__":
    # --- Test 1: all_substrings ---
    assert all_substrings("abc") == ["a", "ab", "abc", "b", "bc", "c"]
    assert all_substrings("x") == ["x"]
    assert all_substrings("") == []
    print("Exercise 1 (all_substrings) PASSED!")

    # --- Test 2: first_at_least ---
    # assert first_at_least([1, 3, 3, 3, 7, 9], 3) == 1
    # assert first_at_least([1, 3, 3, 3, 7, 9], 4) == 4
    # assert first_at_least([1, 3, 3, 3, 7, 9], 10) == -1
    # assert first_at_least([5, 5, 5], 5) == 0
    # assert first_at_least([], 1) == -1
    # print("Exercise 2 (first_at_least) PASSED!")

    # --- Test 3: next_greater_values ---
    # assert next_greater_values([2, 1, 5, 3, 6]) == [5, 5, 6, 6, -1]
    # assert next_greater_values([4, 3, 2, 1]) == [-1, -1, -1, -1]
    # assert next_greater_values([1, 2, 3]) == [2, 3, -1]
    # assert next_greater_values([]) == []
    # print("Exercise 3 (next_greater_values) PASSED!")

    # --- Test 4: count_unique_pairs ---
    # assert count_unique_pairs([1, 5, 1, 5, 3, 3], 6) == 2
    # assert count_unique_pairs([2, 2, 2, 2], 4) == 1
    # assert count_unique_pairs([1, 2, 3], 10) == 0
    # assert count_unique_pairs([], 0) == 0
    # print("Exercise 4 (count_unique_pairs) PASSED!")

    # --- Test 5: merge_ranges ---
    # assert merge_ranges([[6, 8], [1, 3], [2, 4], [8, 10]]) == [[1, 4], [6, 10]]
    # assert merge_ranges([[1, 10], [2, 3], [4, 5]]) == [[1, 10]]
    # assert merge_ranges([]) == []
    # print("Exercise 5 (merge_ranges) PASSED!")

    # --- Test 6: can_complete_tasks ---
    # assert can_complete_tasks(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) is True
    # assert can_complete_tasks(3, [[1, 0], [2, 1], [0, 2]]) is False
    # assert can_complete_tasks(3, []) is True
    # print("Exercise 6 (can_complete_tasks) PASSED!")

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        Idea: we use a monotonic stack. Each element in this stack is of the form (temp, temp's idx)
        We need to keep the ideas in an array size len(temperatures) = n
        Each element of ans needs to contain current_idx - old_idx (wherever we are iterating at) and
        this gets populated whenever we start popping

        Complexity:
        - Time: O(n): the for loop is O(n), the while loop goes over all the elements at most once as
        we're pushing AND popping and realistically speaking, it will push and pop stuff on the stack
        at most once, i.e. 2n operations. All stack operations are constant.
        - Space: O(n) since we are creating the stack as well as dists.
        """

        n = len(temperatures)
        dists = [0] * n
        stk = []

        for curr_idx, temp in enumerate(temperatures):
            # check if stack exists and the mon stack property is violated
            # stk[-1][0] is the first element of the top of the stk.
            while stk and stk[-1][0] < temp:
                old_temp, old_idx = stk.pop() # get an old temp and idx off the stack
                dists[old_idx] = curr_idx - old_idx # future days
            stk.append((temp, curr_idx))

        # no need to clean up the rest of the elements in the stack, since the default is 0 anw.
        return dists
        
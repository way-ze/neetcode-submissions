class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        my solution 1 repeated the "traditional binary search a lot"
        """
        L = 0
        R = len(nums) - 1

        # first check in which "half" target is in.
        is_t_in_smaller_half = (target < nums[0]) 

        while L <= R:
            M = L + (R - L ) // 2
            if nums[M] == target:
                return M

            # we can create a new bool called is_m_in_smaller_half
            # and check if they match!
            
            is_m_in_smaller_half = (nums[M] < nums[0])

            if is_t_in_smaller_half == is_m_in_smaller_half:
                # both t and m are in the correct halves:
                # and we can perform normal BS
                if nums[M] < target:
                    L = M + 1
                else:
                    R = M - 1
            else:
                if is_t_in_smaller_half:
                    # t in smaller, m in larger
                    L = M + 1
                else: # t in larger, m in smaller
                    R = M - 1
        return -1
        
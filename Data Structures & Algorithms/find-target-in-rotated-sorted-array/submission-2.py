class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        We have two halves again
        """
        L = 0
        R = len(nums) - 1

        # first check in which "half" target is in.
        is_t_in_smaller_half = (target < nums[0]) 
        print(is_t_in_smaller_half)

        while L <= R:
            M = L + (R - L ) // 2
            if nums[M] == target:
                return M
            
            if nums[M] < nums[0]:
                # M is in the smaller half after pivot
                if is_t_in_smaller_half:
                    # great! we can do traditional search
                    if nums[M] < target:
                        L = M + 1
                    else:
                        R = M - 1
                else:
                    R = M - 1 

            else:
                # M is in the larger half before the pivot
                if is_t_in_smaller_half:
                    # M is completely wrong so move forward
                    L = M + 1
                else:
                    # great! do traditional search
                    if nums[M] < target:
                        L = M + 1
                    else:
                        R = M - 1
        return -1

"""
class Solution:
    def findMin(self, nums: List[int]) -> int:
        L = 0
        R = len(nums) - 1
        ans = 0
        while L <= R:
            M = L + (R - L) // 2
            if nums[M] < nums[0]: # nums[M] is in the "smaller" half
                ans = M
                R = M - 1 # look for a smaller candidate
            else: # M is in the "bigger" half
                L = M + 1
        return nums[ans]

"""

        
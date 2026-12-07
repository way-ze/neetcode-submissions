# Without sorting which is probably the actual aim of the question
# Let's use quickselect
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # target index = len(nums)-k
        target_k = len(nums) - k

        def quickSelect(l, r): # which portion
            pivot = nums[r] # choose rightmost value
            p = l # l pointer

            for i in range(l, r):
                if nums[i] <= pivot:
                    nums[p], nums[i] = nums[i], nums[p] # can swap like this!
                    p += 1
            # Swap pivot value to p index
            nums[p], nums[r] = nums[r], nums[p]

            if target_k < p:
                return quickSelect(l, p - 1) # look at left portion
            elif target_k > p:
                return quickSelect(p + 1, r) # look at right portion
            else:
                return nums[p] # we are sure

        return quickSelect(0, len(nums) - 1)

        
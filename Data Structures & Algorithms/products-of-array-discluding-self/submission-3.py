class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Naive ansatz is to use the division
        # multiply all four numbers together
        # divide it four times per element and we're done.
        # This doesn't work for zeros though...

        # Prefix vs suffix!!!!!
        lenN = len(nums)
        prefixes = [1] * lenN
        suffixes = [1] * lenN
        results = [1] * lenN
        prefixes[0] = nums[0]
        suffixes[-1] = nums[-1]

        for i in range(1, lenN-1):
            prefixes[i] = nums[i] * prefixes[i-1]
        for i in range(lenN-2, 0, -1):
            suffixes[i] = nums[i] * suffixes[i+1]
        # print(prefixes)
        
        results[0] = suffixes[1]
        results[-1] = prefixes[lenN-2]
        
        for i in range(1, lenN-1):
            results[i] = prefixes[i-1] * suffixes[i+1]

        return results


        
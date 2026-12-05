# The brute force way would be to sort the array nums O(nlogn) and then iterate
# through the array, landing on the first duplicate. However, I assume we need
# to use a hash map.

# I would ask the interviewer if I'm allowed to use Counter. Here I will use a
# classic hashmap, which is O(n) in time and O(n) space.

# After implementing a more complicated counter, I realised I can use a set
# which is much easier as I just need it to appear once.
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicates = set()
        for num in nums:
            if num in duplicates:
                return True
            else:
                duplicates.add(num)
        return False
        
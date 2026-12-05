class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # naive idea is to sum every pair up with each other, but this would be
        # O(n^2) time. 
        
        # idea is to store the index of target - nums[i] into the map
        # so that as soon as we see that number again, we output
        # map[value] = idx of target - nums

        hashmap = {}
        for i in range(len(nums)):
            if nums[i] in hashmap:
                if i > hashmap[nums[i]]:
                    return [hashmap[nums[i]], i]
                else:
                    return [i, hashmap[nums[i]]]
            hashmap[target - nums[i]] = i
        return
        
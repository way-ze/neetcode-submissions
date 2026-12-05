class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() # taks O(nlogn)
        res = []
        # idxs = set()
        
        for i in range(len(nums)):
            L = i+1 # brother. This saves the whole L!=i stuff
            R = len(nums) - 1
            if i > 0:
                if nums[i] == nums[i - 1]: # already considered
                    print("duplicate")
                    continue
            steps = 0
            while L < R:
                # print(f"i={i}, L={L}, R={R}")
                if nums[L] + nums[R] > -nums[i]:
                    R -= 1
                elif nums[L] + nums[R] < -nums[i]:
                    L += 1
                else:
                    # it's already sorted!!!!
                    res.append(tuple([nums[i], nums[L], nums[R]]))
                    L += 1
                    while L < R and nums[L] == nums[L - 1]:
                        L += 1
        # # print(idxs)
        # for i, j, k in idxs:
        #     res.append([i, j, k])
        return res
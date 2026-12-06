class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        Idea: we keep a running tally of the maximum money we can
        get when robbing the previous i houses
        We can either use a maxmoney DP array or even better we just
        keep the last two guys.
        """
        if len(nums) == 1:
            return nums[0]

        # otherwise we have min 2
        mon_doubleprev = nums[0]
        mon_prev = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            # iterate through 2 until end
            temp = mon_prev
            
            # check how much it would be to rob next house
            mon_rob_next = mon_doubleprev + nums[i]
            
            # if mon_prev > mon_rob_next: # not worth robbing next
            #     # mon_prev stays
            #     mon_doubleprev = mon_prev
            # else:
            #     # rob next house
            #     mon_prev = mon_rob_next
            #     mon_doubleprev = temp

            # actually easier to just always move mon_doubleprev
            # forward regardless
            mon_doubleprev = temp
            if mon_prev <= mon_rob_next:
                mon_prev = mon_rob_next




        return mon_prev
        
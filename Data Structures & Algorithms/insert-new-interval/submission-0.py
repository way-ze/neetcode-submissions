class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        """
        Idea: Non overlapping ansatz... covers all the edge cases
        we consider new interval (which we will call merged and assimilates other intervals)
        either:
        - the current interval is completely to the left of merged -> append it to res
        - the current interval is completely to the right of merged -> append it to res

        if neither of those cases, then we simply have one which is indeed overlapping
        we can begin the merging process:
        - if leftint's start < merged's start, set merged's start to leftint's start
        - if merged's end < rightint's end, set merged's end to rightint's end
        
        At the end, append merge
        """
        merged = newInterval.copy()
        res = []

        for i, interval in enumerate(intervals): # the i helps for the appending phase
            # check if interval is completely to left
            if interval[1] < merged[0]:
                res.append(interval)
            # check if interval is completely to right
            # THEN THE MERGED IS COMPLETELY DONE WITH ASSIMILATING
            elif merged[1] < interval[0]:
                res.append(merged)
                # res.append(interval)
                return res + intervals[i:]
            else: # there's an overlap somewhere
                merged[0] = min(merged[0], interval[0])
                merged[1] = max(merged[1], interval[1])
        res.append(merged) # if merged belongs at the end
        return res


"""
Complexity analysis:
- Space: res takes O(n) space where n is the length of intervals
- Time: O(n) as worst case merged can eat up all the intervals
"""        
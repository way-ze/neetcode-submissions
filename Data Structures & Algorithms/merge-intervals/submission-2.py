class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
        This is very similar to the previous one except we're looking at pairwise
        intervals. Note: the intervals aren't necessarily sorted!
        We need to ask if we can sort by beginning:

        pseudocode:
        - initialise merged as intervals[0], initialise a results array
        - loop over all intervals, checking
            - if merged doesn't hit the next interval:
                - append merged to a results
                - set merged to the next interval
            - else: (there's an overlap)
                - set the end of merged to max(end_of_merged, end_of_next_int)

        we return merged

        Complexity: let n be the number of intervals.
        - Time: O(n) (we loop through all the intervals once; each append / resetting end is constant)
        - Space: O(n) extra (res.)
        """

        # m_intervals = intervals.copy()
        intervals.sort()
        merged = intervals[0]
        # print(sorted(intervals))
        res = []


        for i in range(1, len(intervals)):
            # skip over last interval as nothing to merge
            # check if current merged DOESN't overlap with the next interval
            # i.e. current merged end is smaller than beginning of next interval
            # OR current merged beginning is larger than beginning of next interval
            
            # print(f"merged = {merged}")
            # print(f"intervals[i] = {intervals[i]}")
            
            if merged[1] < intervals[i][0] or intervals[i][1] < merged[0]: 
                res.append(merged) # reached end of merged. Safe to append
                merged = intervals[i] # start next cycle
            else:
                # overlap detected
                # print("overlap!")
                merged[1] = max(merged[1], intervals[i][1])
                # print(f"new merged end = {merged[1]}")
                merged[0] = min(merged[0], intervals[i][0])
                # print(f"new merged start = {merged[0]}")
        
        # No more merging is needed, append last array
        res.append(merged)
        return res
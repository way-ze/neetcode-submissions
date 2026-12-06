class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        """
        I'm assuming we're using a maxheap here
        """
        heapq.heapify_max(stones)
        while len(stones) > 1:
            y = heapq.heappop_max(stones) # no need to check x == y
            x = heapq.heappop_max(stones) # as both stones are destroyed anw.
            if x < y:
                heapq.heappush_max(stones, y - x)
        if not stones:
            return 0
        else:
            return stones[0]


"""
Complexity Analysis:
- Time: Heapify_maxing stones takes O(n).
Worst case the while loop goes n times and each heappop takes O(logn.)
Worst case we're heappushing once every time with O(logn), so O(nlogn) in total.
- Space: O(n) because we're converting stones to a heap.
"""
        
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        """
        I'm assuming we're using a maxheap here
        """
        heapq.heapify_max(stones)
        while len(stones) > 1:
            y = heapq.heappop_max(stones)
            x = heapq.heappop_max(stones)
            if x == y:
                pass
            if x < y:
                heapq.heappush_max(stones, y - x)
        if not stones:
            return 0
        else:
            return stones[0]
        
from heapq import heapify, heappop, heappush

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # initalise
        self.minHeap = nums
        self.k = k

        # now convert nums into a minheap
        heapify(self.minHeap)

        # pop elements until heapify is the correct length
        while len(self.minHeap) > self.k:
            heappop(self.minHeap)


    def add(self, val: int) -> int:
        heappush(self.minHeap, val)
        if len(self.minHeap) > self.k:
            heappop(self.minHeap)
        return self.minHeap[0]

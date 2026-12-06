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


"""
Complexity Analysis:
- Space: O(n) as we are creating a heap which is max n (k) elements
- Time:
    - Init: heapifying takes O(n), popping takes O(logn) and we do it at most n times, so O(nlogn)
    - Add: pushing takes O(logn), popping takes O(logn), returning min is constant, so O(logn) every time add is called.
"""

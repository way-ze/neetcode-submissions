import heapq
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        """
        Idea is to use a maxheap as we have the k closest
        """

        def distance_to_zero(p: List[int]):
            # pi = [xi, yi]
            return math.sqrt(p[0]**2 + p[1]**2)
        
        # initialise distances and iterate
        # we want the tuples to be of structure (dist, point coordinates)
        dist_point = [(0,[0, 0])] * len(points)
        for i in range(len(points)):
            dist_point[i] = (distance_to_zero(points[i]), points[i])
        # Heaps can store tuples...
        # point_to_distance = {tuple(points[i]): distances[i] for i in range(len(points))}

        # convert to heap
        heapq.heapify_max(dist_point)
        while len(dist_point) > k:
            heapq.heappop_max(dist_point)
        
        res = []
        for _, point in dist_point:
            res.append(point)

        return res
        
"""
Complexity Analysis: let n be len(points)
Time: O(nlogn)
- distance_to_zero takes constant time (as points will always be length 2)
- first for loop takes O(n) time
- heapifying dist_point takes O(n) time
- the while loop runs n-k times. k can be worst case size 1, heappop_max is logn -> O(nlogn)
- appending the point to res takes O(k) where k < n

Space: O(n) for the heap and res
- I made a bunch of unnecessary stuff such as the square rooting
"""
        
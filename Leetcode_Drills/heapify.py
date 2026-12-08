"""
Build min heap 
time: O(n), Space: O(1)
Following Greg Hogg's video 
https://youtu.be/E2v9hBgG6gE

A min-heap is a type of binary tree for which every parent node has a value <= any of its children

Example:

    -1
   /   |    is a heap     
  2    3 

"""

import heapq

A = [-4, 3, 1, 0, 2, 5, 10, 8, 12, 9]
heapq.heapify(A)
print(A)
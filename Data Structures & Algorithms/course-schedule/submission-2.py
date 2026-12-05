from collections import deque
# Topological sort version
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Build Adjacency Map
        # do sort

        preMap = {i: [] for i in range(numCourses)}
        # EDGE ORDERING!!!!!!!!!
        for course, pre in prerequisites:
            preMap[pre].append(course)

        # start top sort
        in_degree = [0] * numCourses
        for i in range(numCourses):
            for to in preMap[i]:
                in_degree[to] += 1
                
        Q = deque()
        for crs_idx in range(numCourses):
            if in_degree[crs_idx] == 0:
                Q.append(crs_idx) # found "completeable course"
        
        idx = 0
        toporder = [0] * numCourses
        while Q: # start bfs
            at = Q.popleft()
            toporder[idx] = at
            idx += 1
            for to in preMap[at]:
                in_degree[to] -= 1 # decrement once from any guys depending on to
                if in_degree[to] == 0: # now completable
                    Q.append(to)
        print(idx)
        print(toporder)
        if idx != numCourses:
            return False

        return True
        
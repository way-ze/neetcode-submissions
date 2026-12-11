from collections import deque, defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        adj = defaultdict(list)
        in_degree = [0] * numCourses
        res = []

        # build adj list
        for course, pre in prerequisites:
            adj[pre].append(course)
            in_degree[course] += 1
        
        # make queue
        queue = deque()
        for course in range(numCourses):
            if in_degree[course] == 0:
                queue.append(course)
        
        # perform top sort
        completable = 0
        while queue:
            current = queue.popleft()
            completable += 1
            res.append(current)
            for course in adj[current]: # lists courses which depend on current
                in_degree[course] -= 1
                if in_degree[course] == 0:
                    queue.append(course)

        if completable == numCourses:
            return res
        else: # cycle
            return []
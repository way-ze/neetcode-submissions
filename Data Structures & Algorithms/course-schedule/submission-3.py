from collections import deque, defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        in_degree = [0] * numCourses

        for course, pre in prerequisites:
            adj[pre].append(course) # adjacency list
            in_degree[course] += 1

        queue = deque() # queue with completeable courses
        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)

        completable = 0
        # actual kahn
        while queue:
            course = queue.popleft() # we look at a completable course
            completable += 1

            # now look forward to see if there are any other compleable
            # courses now that we just completed course. For this,
            # we can look in our adjacency map
            completeable_thanks_to_course = adj[course]
            for c in completeable_thanks_to_course:
                in_degree[c] -= 1 # decrease the dependents
                if in_degree[c] == 0:
                    queue.append(c) 

        return completable == numCourses
        

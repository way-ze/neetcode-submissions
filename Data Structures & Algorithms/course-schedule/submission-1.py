class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        We need a prerequisite map and a visited hash set
        Prequisite adjacency map helps us determine if we can complete any course fully
        Visited prevents us from going in loops
        """
        # map each course to an empty prerequisite list
        preMap = {i: [] for i in range(numCourses)}

        for crs, pre in prerequisites: # no need to enumerate
            preMap[crs].append(pre) # append each course into the prereq list


        # visitSet: all courses along the current dfs path

        visitSet = set()
        def dfs(crs): # Can the current course be completed?
            # base case
            if crs in visitSet:
                return False # cycle found
            if preMap[crs] == []: # course has no prereqs
                return True

            visitSet.add(crs) # we can start recursively running dfs on its prerequisites
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False

            # if dfs runs correctly, then we return true
            visitSet.remove(crs) # we've visited everything now
            preMap[crs] = [] # now it's "complete"
            return True

        # need to be careful in case graph is not fully connected!
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True
                 
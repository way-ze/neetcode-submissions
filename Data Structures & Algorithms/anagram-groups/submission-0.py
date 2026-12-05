from collections import Counter, defaultdict
# we have to use the 26 trick!!!!!
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        Idea: we collect each word into a counter, and if one
        counter is the same as another, then we can collect them
        into a "box"
        Store the index of each word which belongs into the box into
        each box
        """

        boxes = []
        counters = defaultdict(list)
        for i in range(len(strs)):
            stringcount = [0] * 26
            for char_s in strs[i]:
                code = ord(char_s) - ord('a')
                stringcount[code] += 1
            string_tup = tuple(stringcount)
            counters[string_tup].append(strs[i])
        
        return list(counters.values())



                
        
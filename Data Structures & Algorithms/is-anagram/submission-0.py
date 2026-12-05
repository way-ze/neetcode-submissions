# Ansatz 1: sort both s and t and check if they are equal. O(nlogn) time and
# O(n) space. Not efficient, can use hash map

# Ansatz 2: use a hash map, count per letter in s and count per letter in t
# and compare the two hashmaps? Can either use counter or a classic hashmap.
# I would ask the interviewer beforehand.
from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts_s = Counter()
        counts_t = Counter()

        for char_s in s:
            counts_s[char_s] += 1
        for char_t in t:
            counts_t[char_t] += 1
        
        return counts_s == counts_t
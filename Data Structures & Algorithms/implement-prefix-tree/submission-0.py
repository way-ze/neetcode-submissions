# copying off greg hogg's solution
# Space: O(L) for the three (L is the length of the word)
# Time: O(L) for all three operations as we're looping throgh the whole word

class PrefixTree:

    def __init__(self):
        self.trie = {}
        
    def insert(self, word: str) -> None:
        d = self.trie

        for c in word:
            if c not in d: # have we seen this c before
                # if not:
                d[c] = {} # create an empty dictionary
            d = d[c] # "recursively create the nested dict"

        d['.'] = '.' # End the trie with a full stop
        return

    def search(self, word: str) -> bool:
        d = self.trie
        for c in word:
            if c not in d:
                return False # found a non match -> forget
            d = d[c] # go down one layer
        return '.' in d # did we reach the full stop?
        # do we have that particular word?
        

    def startsWith(self, prefix: str) -> bool:
        d = self.trie
        for c in prefix:
            if c not in d:
                return False # found a non match -> forget
            d = d[c] # go down one layer
        return True
        
        
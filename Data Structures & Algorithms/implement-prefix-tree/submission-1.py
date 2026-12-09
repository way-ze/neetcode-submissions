# more classic solution, same as Hogg's nested dict
# actually I like this more

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_end = True
            

    def search(self, word: str) -> bool:
        curr = self.root
        for c in word:
            if c not in curr.children:
                return False # for sure wrong
            # go back down one level
            curr = curr.children[c]
        # are we actually at the end
        return curr.is_end
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            if c not in curr.children:
                return False # for sure wrong
            # go back down one level
            curr = curr.children[c]
        # are we actually at the end
        return True
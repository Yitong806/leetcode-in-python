class TreeNode:
    def __init__(self, c):
        self.c = c
        self.children: dict = {}

BASE = '\x00'
EOW = '\x04'

class Trie:
    def __init__(self):
        self.root = TreeNode(BASE)

    def insert(self, word: str) -> None:
        current = self.root
        for c in word:
            if c not in current.children:
                current.children[c] = TreeNode(c)
            current = current.children[c]
        current.children[EOW] = TreeNode(EOW)

    def search(self, word: str) -> bool:
        current = self.root
        for c in word:
            if c not in current.children:
                return False
            current = current.children[c]
        return EOW in current.children

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for c in prefix:
            if c not in current.children:
                return False
            current = current.children[c]
        return True


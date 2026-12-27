class TrieNode:
    letter: str
    children: list
    is_end_word: bool

    def __init__(self, letter: str = ""):
        self.letter = letter
        self.children = [None for _ in range(26)]
        self.is_end_word = False

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        ptr = 0
        curr = self.root
        while ptr < len(word):
            if ptr == len(word) - 1:
                last_letter = True
            else:
                last_letter = False
            ch_index = ord(word[ptr]) - ord("a")
            if curr.children[ch_index] is None:
                curr.children[ch_index] = TrieNode(word[ptr])
            if curr.children[ch_index].is_end_word == False:
                curr.children[ch_index].is_end_word = last_letter
            curr = curr.children[ch_index]
            ptr += 1

    def search(self, word: str) -> bool:
        ptr = 0
        curr = self.root
        while ptr < len(word):
            ch_index = ord(word[ptr]) - ord("a")
            if curr.children[ch_index] is None:
                return False
            else:
                curr = curr.children[ch_index]
                ptr += 1
        return curr.is_end_word

    def startsWith(self, prefix: str) -> bool:
        ptr = 0
        curr = self.root
        while ptr < len(prefix):
            ch_index = ord(prefix[ptr]) - ord("a")
            if curr.children[ch_index] is None:
                return False
            else:
                curr = curr.children[ch_index]
                ptr += 1
        return True
        
        
class TrieNode:
    def __init__(self, letter: str = ""):
        self.letter = letter
        self.children = [None] * 26
        self.is_end_word = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()
        
    def addWord(self, word: str) -> None:
        ptr = 0
        curr = self.root
        while ptr < len(word):
            if ptr == len(word) - 1:
                end_of_word = True
            else:
                end_of_word = False
            ch_index = ord(word[ptr]) - ord("a")
            if curr.children[ch_index] is None:
                curr.children[ch_index] = TrieNode(word[ptr])
            if curr.children[ch_index].is_end_word == False:
                curr.children[ch_index].is_end_word = end_of_word
            curr = curr.children[ch_index]
            ptr += 1

    def search(self, word: str) -> bool:
        ptr = 0
        curr = self.root
        while ptr < len(word):
            ch_index = ord(word[ptr]) - ord("a")
            if word[ptr] != ".":
                if curr.children[ch_index] is None:
                    return False
                else:
                    curr = curr.children[ch_index]
                    ptr += 1
            else:
                potential_letters = []
                for t in curr.children:
                    if t is not None:
                        potential_letters.append(t)
                if potential_letters == []:
                    return False
                rest_of_word = word[ptr+1::]
                for t in potential_letters:
                    temp_dict = WordDictionary()
                    temp_dict.root = t
                    if temp_dict.search(rest_of_word) == True:
                        return True
                return False
        return curr.is_end_word
                    

        

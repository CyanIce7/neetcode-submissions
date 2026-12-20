class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        lengths = []
        for s in strs:
            encoded_string += str(len(s))
            encoded_string += "#"
            encoded_string += s
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_string = []
        pointer = 0
        while pointer < len(s):
            num_str = ""
            while s[pointer] != "#":
                num_str += s[pointer]
                pointer += 1
            pointer += 1
            str_len = int(num_str)
            decoded_string.append(s[pointer:pointer+str_len])
            pointer += str_len
        return decoded_string

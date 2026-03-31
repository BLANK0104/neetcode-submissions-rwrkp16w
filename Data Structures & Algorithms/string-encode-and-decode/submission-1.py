class Solution:

    def encode(self, strs: list[str]) -> str:
        encoded_string = ""
        for s in strs:
            encoded_string += str(len(s)) + "##" + s
        return encoded_string

    def decode(self, s: str) -> list[str]:
        decoded_strings = []
        i = 0
        while i < len(s):
            j = i
            while s[j:j+2] != "##":
                j += 1
            length = int(s[i:j])
            i = j + 2
            decoded_strings.append(s[i:i+length])
            i += length
        return decoded_strings

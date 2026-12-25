class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString = ""
        for i in range(len(strs)):
            encodedString += str(len(strs[i]))
            encodedString += "#"
            encodedString += strs[i]
        print(encodedString)
        return encodedString

    def decode(self, s: str) -> List[str]:
        decodedStrings = []
        index = 0
        length = ""
        while index < len(s):
            if s[index] == "#":
                currentLength = int(length)
                length = ""
                index += 1
                decodedString = s[index:index + currentLength]
                decodedStrings.append(decodedString)
                index = index + currentLength
            else:
                length += s[index]
                index += 1
        return decodedStrings



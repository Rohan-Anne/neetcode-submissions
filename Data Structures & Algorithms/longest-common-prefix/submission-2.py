class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 0: return ""
        if len(strs) == 1: return strs[0]
        characterIndex = 0
        longestPrefix = ""
        while characterIndex < len(strs[0]):
            currentCharacter = strs[0][characterIndex]
            print(characterIndex)
            print(currentCharacter)
            for i in range(1, len(strs)):
                if characterIndex >= len(strs[i]) or strs[i][characterIndex] != currentCharacter:
                    return longestPrefix
            longestPrefix += currentCharacter;
            characterIndex += 1;
        return longestPrefix
        
        

        
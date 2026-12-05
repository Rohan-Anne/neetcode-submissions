class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = dict()
        for i in range(len(strs)):
            count = [0] * 26
            for j in range(len(strs[i])):
                count[ord(strs[i][j]) - ord('a')] += 1
            count = tuple(count)
            if count in anagrams:
                anagrams[count].append(strs[i])
            else:
                anagrams[count] = [strs[i]]
        return list(anagrams.values())

        
        
        
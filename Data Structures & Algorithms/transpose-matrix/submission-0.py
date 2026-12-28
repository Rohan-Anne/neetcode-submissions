class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        transpose = []
        index = -1
        for i in range(len(matrix[0])):
            transpose.append([])
            index += 1
            for j in range(len(matrix)):
                transpose[index].append(matrix[j][i])
        return transpose
        
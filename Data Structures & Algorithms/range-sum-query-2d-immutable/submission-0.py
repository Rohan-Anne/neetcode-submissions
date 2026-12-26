class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix
        for row in range(len(self.matrix)):
            currentRowSum = 0
            for col in range(len(self.matrix[row])):
                currentRowSum += matrix[row][col]
                prevColSum = 0
                if row > 0:
                    prevColSum = self.matrix[row - 1][col]
                self.matrix[row][col] = currentRowSum + prevColSum
        
        



        
        
   
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # 1 2 3
        # 4 5 6
        # 7 8 9

        # 1 3 6
        # 5 12 21
        # 12 27 45

        # to get top right 2x2, use 21 - 5 
        # to get bottom right 2x2, use 45 - 12 - 6 + 1
        # to get top left 2x2, use 12 
        # to get bottom left 2x2, use 27 - 3

        
        # 3 3 4 8 10
        # 8 14 18 24 27
        # 9 17 21 28 36
        # 13 22 26 34 49
        # 14 23 30 38 58
        topStripSubtracted = False
        leftStripSubtracted = False
        currentValue = self.matrix[row2][col2]
        if row1 - 1 >= 0:
            topStripSubtracted = True
            currentValue -= self.matrix[row1 - 1][col2]
        if col1 - 1 >= 0:
            leftStripSubtracted = True
            currentValue -= self.matrix[row2][col1 - 1]
        if topStripSubtracted and leftStripSubtracted:
            currentValue += self.matrix[row1 - 1][col1 - 1]
        return currentValue
        
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)
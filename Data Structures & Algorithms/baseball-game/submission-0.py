class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []
        runningSum = 0
        for i in range(len(operations)):
            if operations[i] == '+':
                sumScore = scores[-1] + scores[-2]
                scores.append(sumScore)
                runningSum += sumScore
            elif operations[i] == 'D':
                doubleScore = scores[-1] * 2
                scores.append(doubleScore)
                runningSum += doubleScore
            elif operations[i] == 'C':
                removedValue = scores.pop()
                runningSum -= removedValue
            else:
                scores.append(int(operations[i]))
                runningSum += int(operations[i])
        return runningSum

            
        
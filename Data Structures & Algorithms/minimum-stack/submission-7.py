class MinStack:

    def __init__(self):
        self.minimums = []
        self.stack = []


        

    def push(self, val: int) -> None:
        if not self.stack:
            self.minimums.append(val)
        if val <= self.minimums[-1]:
            self.minimums.append(val)
        self.stack.append(val)
    def pop(self) -> None:
        value = self.stack.pop()
        if value == self.minimums[-1]:
            self.minimums.pop()
    def top(self) -> int:
        return self.stack[-1]
    def getMin(self) -> int:
        return self.minimums[-1]
        

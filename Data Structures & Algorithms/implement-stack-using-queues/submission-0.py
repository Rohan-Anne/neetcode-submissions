class MyStack:

    def __init__(self):
        # Stack from 2 queues
        # stack representation we want: [1 2 3 4]
        # queue1: [2 1]
        # queue2: []
        self.queue1 = []
        self.queue2 = []
        
        
       

        

    def push(self, x: int) -> None:
        while self.queue1:
            value = self.queue1.pop(0)
            self.queue2.append(value)
        self.queue1.append(x)
        while self.queue2:
            value = self.queue2.pop(0)
            self.queue1.append(value)
    
    def pop(self) -> int:
        return self.queue1.pop(0)
    
    def top(self) -> int:
        return self.queue1[0]
        

    def empty(self) -> bool:
        return not self.queue1
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
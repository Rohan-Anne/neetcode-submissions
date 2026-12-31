class MyCircularQueue:

    def __init__(self, k: int):
        self.queue = []
        for i in range(k):
            self.queue.append(-1)
        self.capacity = k
        self.frontIndex = 0
        self.numElements = 0
        
    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        self.queue[(self.frontIndex + self.numElements) % self.capacity] = value
        self.numElements += 1
        return True

        
    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self.queue[self.frontIndex] = -1
        self.frontIndex = (self.frontIndex + 1) % self.capacity
        self.numElements -= 1
        return True
        

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self.queue[self.frontIndex]
        

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        return self.queue[(self.frontIndex + self.numElements - 1) % self.capacity]


    def isEmpty(self) -> bool:
        return self.numElements == 0
        

    def isFull(self) -> bool:
        return self.numElements == self.capacity
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()
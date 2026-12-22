class MyHashSet:

    def __init__(self):
        self.currentSet = [0] * 31251

    def add(self, key: int) -> None:
        index = key // 32
        bit = key % 32
        self.currentSet[index] = self.currentSet[index] | (1 << bit)
    def remove(self, key: int) -> None:
        index = key // 32
        bit = key % 32
        self.currentSet[index] = self.currentSet[index] & ~(1 << bit)
    def contains(self, key: int) -> bool:
        index = key // 32
        bit = key % 32
        if ((self.currentSet[index] >> bit) & 1):
            return True
        return False

        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)
class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, key):
        if not root:
            root = TreeNode(key)
            return root
        if key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        return root
    
    def delete(self, root, key):
        if not root:
            return root
        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            if not root.right:
                root = root.left
            else:
                replacement = root.right
                while replacement.left:
                    replacement = replacement.left
                root.key = replacement.key
                root.right = self.delete(root.right, replacement.key)
        return root
        
    def search(self, root, key):
        if not root:
            return False
        if root.key == key:
            return True
        elif key < root.key:
            return self.search(root.left, key)
        else:
            return self.search(root.right, key)

class MyHashSet:

    def __init__(self):
        self.capacity = 10000
        self.buckets = [BST() for i in range(self.capacity)]



    def add(self, key: int) -> None:
        index = key % self.capacity
        self.buckets[index].root = self.buckets[index].insert(self.buckets[index].root, key)
        

    def remove(self, key: int) -> None:
        index = key % self.capacity
        self.buckets[index].root = self.buckets[index].delete(self.buckets[index].root, key)

    def contains(self, key: int) -> bool:
        index = key % self.capacity
        return self.buckets[index].search(self.buckets[index].root, key)
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)
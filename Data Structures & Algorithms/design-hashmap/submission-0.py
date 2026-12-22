class TreeNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, key, value):
        if not root:
            return TreeNode(key, value)
        if key == root.key:
            root.value = value
            return root
        elif key < root.key:
            root.left = self.insert(root.left, key, value)
        else:
            root.right = self.insert(root.right, key, value)
        return root
    def remove(self, root, key):
        if not root:
            return root
        if key < root.key:
            root.left = self.remove(root.left, key)
        elif key > root.key:
            root.right = self.remove(root.right, key)
        else:
            if not root.right:
                root = root.left
            else:
                replacement = root.right
                while replacement.left:
                    replacement = replacement.left
                root.key = replacement.key
                root.value = replacement.value
                root.right = self.remove(root.right, replacement.key)      
        return root
    def contains(self, root, key):
        if not root:
            return None
        if key == root.key:
            return root
        elif key < root.key:
            return self.contains(root.left, key)
        else:
            return self.contains(root.right, key)
    
class MyHashMap:

    def __init__(self):
        self.currentMap = BST()

    def put(self, key: int, value: int) -> None:
        currentRoot = self.currentMap.contains(self.currentMap.root, key)
        if currentRoot:
            currentRoot.value = value
        else:
            self.currentMap.root = self.currentMap.insert(self.currentMap.root, key, value)

    def get(self, key: int) -> int:
        currentRoot = self.currentMap.contains(self.currentMap.root, key)
        if currentRoot:
            return currentRoot.value
        return -1
    def remove(self, key: int) -> None:
        currentRoot = self.currentMap.contains(self.currentMap.root, key)
        if currentRoot:
            self.currentMap.root = self.currentMap.remove(self.currentMap.root, key)
        
        
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)
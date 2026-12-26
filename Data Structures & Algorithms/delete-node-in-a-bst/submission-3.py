# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        currentNode = root
        if currentNode:
            if key < currentNode.val:
                currentNode.left = self.deleteNode(currentNode.left, key)
            elif key > currentNode.val:
                currentNode.right = self.deleteNode(currentNode.right, key)
            else:
                if not currentNode.right:
                    currentNode = currentNode.left
                    return currentNode
                else:
                    successor = currentNode.right
                    while successor.left:
                        successor = successor.left
                    replacementVal = successor.val
                    currentNode.right = self.deleteNode(currentNode.right, replacementVal)
                    currentNode.val = replacementVal
                    return currentNode
        return root

        
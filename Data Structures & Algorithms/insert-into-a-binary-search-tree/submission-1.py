# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root is None:
            return TreeNode(val)
        currentNode = root
        oldRoot = root
        while currentNode:
            if val < currentNode.val:
                if currentNode.left:
                    currentNode = currentNode.left
                else:
                    currentNode.left = TreeNode(val)
                    break
            else:
                if currentNode.right:
                    currentNode = currentNode.right
                else:
                    currentNode.right = TreeNode(val)
                    break
        return oldRoot

        
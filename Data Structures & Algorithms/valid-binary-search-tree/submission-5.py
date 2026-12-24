# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return False
        
        return self.isValidTree(root, float('-inf'), float('inf'))
        
    
    def isValidTree(self, node, low, high):
        if node is None:
            return True
        if not (low < node.val < high):
            return False
        return (self.isValidTree(node.left, low, node.val) and
                self.isValidTree(node.right, node.val, high))
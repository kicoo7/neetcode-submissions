# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # leaf
        if root.left is None and root.right is None:
            return root

        # either p and q are bigger or smaller than root that means they are on opposite sides (returing root)
        if (p.val < root.val and q.val > root.val) or (p.val > root.val and q.val < root.val) or root.val == p.val or root.val == q.val:
            return root

        # from here on out both of them are bigger or smaller than the root
        if root.right is not None and p.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)

        elif root.left is not None and p.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)

        return root
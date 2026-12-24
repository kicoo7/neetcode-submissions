# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {val: i for i, val in enumerate(inorder)}  # O(1) root lookup
        self.pre = 0  # next root in preorder

        def build(left: int, right: int) -> Optional[TreeNode]:
            # builds the subtree whose inorder range is [left, right]
            if left > right:
                return None

            root_val = preorder[self.pre]
            self.pre += 1
            root = TreeNode(root_val)

            mid = idx[root_val]
            root.left = build(left, mid - 1)    # must build left first
            root.right = build(mid + 1, right)  # preorder is root, left, right
            return root

        return build(0, len(inorder) - 1)
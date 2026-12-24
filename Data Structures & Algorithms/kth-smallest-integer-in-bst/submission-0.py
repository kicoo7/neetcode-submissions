# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
       count = 0
       stack = []

       if root is None:
        return False

       stack.append(root)
    
       while len(stack) > 0:
        if root is None:
            root = stack.pop() # remove the latest
            count +=1

            if count == k:
                return root.val

            # we switch sides
            root = root.right

        else:
            root = root.left
        
        if root is not None:
            stack.append(root)

       

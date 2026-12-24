# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # BFS is with a queue
        if root is None:
            return []

        queue = deque()
        queue.append(root)
        result = []
        while queue:
            levels = []
            max_level = len(queue)

            for i in range(max_level):
                item = queue.popleft()
                levels.append(item.val)

                if item.left:
                    queue.append(item.left)

                if item.right:
                    queue.append(item.right)

            result.append(levels)


        return result




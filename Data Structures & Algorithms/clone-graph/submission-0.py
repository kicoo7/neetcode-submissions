"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        result = Node()
        seen = {}

        if node is None:
            return None

        if len(node.neighbors) == 0:
            return Node(node.val)

        def dfs(currentNode):
            if currentNode.val in seen:
                return seen[currentNode.val]

            clone = Node(currentNode.val)
            seen[currentNode.val] = clone

            for nb in currentNode.neighbors:
                clone.neighbors.append(dfs(nb))

            return clone
                
        return  dfs(node)
        

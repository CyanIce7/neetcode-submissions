# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        
        traversal = []
        queue = deque([root])

        while len(queue) > 0:
            n = len(queue)
            new_level = []
            for _ in range(n):
                next_node = queue.popleft()
                new_level.append(next_node.val)
                for child in (next_node.left, next_node.right):
                    if child is not None:
                        queue.append(child)
            traversal.append(new_level)
        
        return traversal

            



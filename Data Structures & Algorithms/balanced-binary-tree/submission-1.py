# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # Insight: if a subtree is unbalanced, the whole tree is considered unbalanced
        is_balanced = True

        # DFS to evaluate height
        def dfs(root):
            nonlocal is_balanced
            if root is None:
                return 0
            else:
                l_height = dfs(root.left) + 1
                r_height = dfs(root.right) + 1
                if abs(l_height - r_height) > 1:
                    is_balanced = False
                return max(l_height, r_height)

        dfs(root)
        return is_balanced

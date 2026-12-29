# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# Six cases
# 1) root + left sum 
# 2) root + right sum
# 3) left sum only
# 4) right sum only
# 5) root + left sum + right sum
# 6) root only
# Idea: Transfer maximum sum which uses the root, keep the maximum sum in a separate variable

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_sum = -math.inf
        def dfs(root):
            nonlocal max_sum
            # Return value of maximum sum which uses the root
            if root.left is None and root.right is None:
                max_sum = max(max_sum, root.val)
                return root.val
            elif root.left is None:
                right_sum = dfs(root.right)
                new_sum = max(right_sum + root.val, root.val)
                max_sum = max(max_sum, new_sum)
            elif root.right is None:
                left_sum = dfs(root.left)
                new_sum = max(left_sum + root.val, root.val)
                max_sum = max(max_sum, new_sum)
            else:
                right_sum = dfs(root.right)
                left_sum = dfs(root.left)
                new_sum = max(root.val + left_sum, root.val + right_sum, root.val)
                max_sum = max(max_sum, new_sum, root.val + left_sum + right_sum)
            return new_sum
        dfs(root)
        return max_sum

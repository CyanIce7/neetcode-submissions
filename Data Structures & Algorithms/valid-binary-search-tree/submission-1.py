# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        is_bst = True

        def dfs(root, min_bound=-1000000001, max_bound=1000000001):
            nonlocal is_bst

            if root:
                if min_bound < root.val < max_bound:
                    if root.right is None:
                        dfs(root.left, min_bound, root.val)
                    elif root.left is None:
                        dfs(root.right, root.val, max_bound)
                    elif root.right is not None and root.left is not None:
                        dfs(root.left, min_bound, root.val)
                        dfs(root.right, root.val, max_bound)
                else:
                    is_bst = False
        
        dfs(root)
        return is_bst
            

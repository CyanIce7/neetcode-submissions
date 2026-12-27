# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def clone_tree(root):
            if root.left is None and root.right is None:
                return TreeNode(left_right_heights(root))
            elif root.left is None:
                return TreeNode(left_right_heights(root), right=clone_tree(root.right))
            elif root.right is None:
                return TreeNode(left_right_heights(root), left=clone_tree(root.left))
            else:
                return TreeNode(left_right_heights(root), left=clone_tree(root.left), right=clone_tree(root.right))

        def left_right_heights(root):
            if root.left is None and root.right is None:
                return (0, 0, root.val)
            elif root.left is None:
                return (0, 1 + sum(left_right_heights(root.right)[:2]), root.val)
            elif root.right is None:
                return (1 + sum(left_right_heights(root.left)[:2]), 0, root.val)
            else:
                return (1 + sum(left_right_heights(root.left)[:2]), 1 + sum(left_right_heights(root.right)[:2]), root.val)

        new_tree = clone_tree(root)
        res = 0

        def dfs(root, l):
            nonlocal res
            if root.val[0] + 1 == l:
                res = root.val[2]
            elif root.val[0] == 0 and root.val[1] == 0:
                return
            elif root.val[0] + 1 > l:
                dfs(root.left, l)
            elif root.val[0] + 1 < l:
                dfs(root.right, l - root.val[0] - 1)
        
        dfs(new_tree, k)
        return res

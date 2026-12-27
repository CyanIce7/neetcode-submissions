# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sameTree(root, subroot):
            if root is None and subroot is None:
                return True
            elif root is None:
                return False
            elif subroot is None:
                return False
            else:
                print(root.val, subroot.val)
                return root.val == subroot.val and sameTree(root.left, subroot.left) and sameTree(root.right, subroot.right)
        
        if root is None:
            return False
        elif root.val == subRoot.val:
            return any([sameTree(root, subRoot), self.isSubtree(root.left, subRoot), self.isSubtree(root.right, subRoot)])
        else:
            return any([self.isSubtree(root.left, subRoot), self.isSubtree(root.right, subRoot)])

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        interval = [float('-inf'), float('inf')]
        def BSTCheck (root, interval):
            if root is None:
                return True
            if root.val <= interval[0] or root.val >= interval[1]:
                return False
            left = BSTCheck(root.left, [interval[0], root.val])
            right = BSTCheck(root.right, [root.val, interval[1]])
            return left and right
        return BSTCheck(root, interval)
            
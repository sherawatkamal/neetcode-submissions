# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        largestVal = root.val
        good = 0

        def countGoodNodes(root, largestVal):
            nonlocal good

            if root is None:
                return

            if root.val >= largestVal:
                good += 1

            if root.left:
                countGoodNodes(root.left, max(root.val, largestVal))

            if root.right:
                countGoodNodes(root.right, max(root.val, largestVal))

        countGoodNodes(root, largestVal)
        return good

       

        
        
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        if root is None:
            return []
        
        queue = deque([root])
        output = [root.val]

        while queue:
            level = len(queue)
            inserted = False
            for i in range(level):
                node = queue.popleft()
                if node.right:
                    queue.append(node.right)
                    if inserted is False:
                        output.append(node.right.val)
                        inserted = True
                if node.left:
                    queue.append(node.left)
                    if inserted is False:
                        output.append(node.left.val)
                        inserted = True
        return output

                    
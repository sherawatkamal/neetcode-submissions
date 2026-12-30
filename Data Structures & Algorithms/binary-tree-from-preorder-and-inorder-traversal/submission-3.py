class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        inorder_map = {val: idx for idx, val in enumerate(inorder)}
        preIndex = 0

        def build(left, right):
            nonlocal preIndex

            # Base condition
            if left > right:
                return None

            # Create the current root
            root = TreeNode(preorder[preIndex])
            preIndex += 1

            # Find the root's position in inorder
            mid = inorder_map[root.val]

            # Construct smaller subtrees
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)
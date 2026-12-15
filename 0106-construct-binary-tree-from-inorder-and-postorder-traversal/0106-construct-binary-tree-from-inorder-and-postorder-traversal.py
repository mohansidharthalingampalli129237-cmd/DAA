class Solution:
    def buildTree(self, inorder, postorder):

        if not inorder or not postorder:
            return None

        # Last element of postorder is the root
        root = TreeNode(postorder[-1])

        # Find root in inorder
        mid = inorder.index(postorder[-1])

        # Build left subtree
        root.left = self.buildTree(
            inorder[:mid],
            postorder[:mid]
        )

        # Build right subtree
        root.right = self.buildTree(
            inorder[mid + 1:],
            postorder[mid:-1]
        )

        return root
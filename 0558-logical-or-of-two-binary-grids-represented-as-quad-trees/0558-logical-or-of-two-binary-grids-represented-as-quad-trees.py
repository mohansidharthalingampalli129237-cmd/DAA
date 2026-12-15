class Solution:
    def intersect(self, quadTree1, quadTree2):

        # If either entire region is 1,
        # the OR result for the whole region is 1.
        if quadTree1.isLeaf and quadTree1.val:
            return Node(True, True)

        if quadTree2.isLeaf and quadTree2.val:
            return Node(True, True)

        # If both regions are 0, the result is 0.
        if quadTree1.isLeaf and not quadTree1.val:
            return quadTree2

        if quadTree2.isLeaf and not quadTree2.val:
            return quadTree1

        # Both nodes have four children,
        # so recursively OR each corresponding region.
        topLeft = self.intersect(
            quadTree1.topLeft,
            quadTree2.topLeft
        )

        topRight = self.intersect(
            quadTree1.topRight,
            quadTree2.topRight
        )

        bottomLeft = self.intersect(
            quadTree1.bottomLeft,
            quadTree2.bottomLeft
        )

        bottomRight = self.intersect(
            quadTree1.bottomRight,
            quadTree2.bottomRight
        )

        # If all four children are identical leaves,
        # combine them into one leaf.
        if (topLeft.isLeaf and topRight.isLeaf and
            bottomLeft.isLeaf and bottomRight.isLeaf and
            topLeft.val == topRight.val ==
            bottomLeft.val == bottomRight.val):

            return Node(topLeft.val, True)

        # Otherwise, keep four children.
        return Node(
            True,
            False,
            topLeft,
            topRight,
            bottomLeft,
            bottomRight
        )
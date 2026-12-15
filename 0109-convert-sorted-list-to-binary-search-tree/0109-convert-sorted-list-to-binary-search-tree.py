class Solution:
    def sortedListToBST(self, head):

        if not head:
            return None

        if not head.next:
            return TreeNode(head.val)

        # Find middle node
        prev = None
        slow = head
        fast = head

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        # Break the list into two halves
        prev.next = None

        # Middle becomes root
        root = TreeNode(slow.val)

        # Build left subtree
        root.left = self.sortedListToBST(head)

        # Build right subtree
        root.right = self.sortedListToBST(slow.next)

        return root
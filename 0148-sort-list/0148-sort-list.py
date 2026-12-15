class Solution:
    def sortList(self, head):

        # If list is empty or has only one node
        if not head or not head.next:
            return head

        # Find the middle
        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # Split the list
        mid = slow.next
        slow.next = None

        # Sort left half
        left = self.sortList(head)

        # Sort right half
        right = self.sortList(mid)

        # Merge both sorted halves
        return self.merge(left, right)

    def merge(self, left, right):

        dummy = ListNode(0)
        current = dummy

        while left and right:

            if left.val < right.val:
                current.next = left
                left = left.next
            else:
                current.next = right
                right = right.next

            current = current.next

        # Attach remaining nodes
        if left:
            current.next = left

        if right:
            current.next = right

        return dummy.next
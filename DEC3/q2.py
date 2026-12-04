# Nth Node from End of Linked List
class Solution:
    def getNthFromLast(self, head, n: int) -> int:
        if head is None or n <= 0:
            return -1
        fast = head
        for _ in range(n):
            if fast is None:
                return -1
            fast = fast.next

        slow = head
        while fast is not None:
            slow = slow.next
            fast = fast.next
        return slow.val

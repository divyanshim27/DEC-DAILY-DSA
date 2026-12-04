# Linked List Cycle II - Start of Cycle (LeetCode 142)
class Solution:
    def detectCycle(self, head):
        slow = head
        fast = head
        has_cycle = False

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                has_cycle = True
                break

        if not has_cycle:
            return None

        entry = head
        while entry is not slow:
            entry = entry.next
            slow = slow.next
        return entry

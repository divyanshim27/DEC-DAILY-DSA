class DLLNode:
    def __init__(self, data: int, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next


class Solution:
    def insertAtTail(self, head, x: int):
        new_node = DLLNode(x, None, None)
        if head is None:
            return new_node

        curr = head
        while curr.next is not None:
            curr = curr.next

        curr.next = new_node
        new_node.prev = curr
        return head

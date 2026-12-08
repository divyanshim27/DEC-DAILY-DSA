class DLLNode:
    def __init__(self, data: int, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next


class Solution:
    def insertAtHead(self, head, x: int):
        new_node = DLLNode(x, None, head)
        if head is not None:
            head.prev = new_node
        return new_node

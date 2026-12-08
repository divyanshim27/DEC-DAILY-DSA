class DoublyNode:
    def __init__(self, val: int, prev_node=None, next_node=None):
        self.val = val
        self.prev = prev_node
        self.next = next_node


class MyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        if index < self.size // 2:
            curr = self.head
            for _ in range(index):
                curr = curr.next
        else:
            curr = self.tail
            for _ in range(self.size - 1 - index):
                curr = curr.prev

        return curr.val

    def addAtHead(self, val: int) -> None:
        new_node = DoublyNode(val, None, self.head)
        if self.head is not None:
            self.head.prev = new_node
        else:
            self.tail = new_node
        self.head = new_node
        self.size += 1

    def addAtTail(self, val: int) -> None:
        new_node = DoublyNode(val, self.tail, None)
        if self.tail is not None:
            self.tail.next = new_node
        else:
            self.head = new_node
        self.tail = new_node
        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return
        if index == 0:
            self.addAtHead(val)
            return
        if index == self.size:
            self.addAtTail(val)
            return

        curr = self.head
        for _ in range(index):
            curr = curr.next

        prev_node = curr.prev
        new_node = DoublyNode(val, prev_node, curr)
        prev_node.next = new_node
        curr.prev = new_node
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return

        target = self.head
        for _ in range(index):
            target = target.next

        if target.prev is not None:
            target.prev.next = target.next
        else:
            self.head = target.next

        if target.next is not None:
            target.next.prev = target.prev
        else:
            self.tail = target.prev

        self.size -= 1

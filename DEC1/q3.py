# Insert at Head of Linked List
class Node:
    def __init__(self, data: int, next_node=None):
        self.data = data
        self.next = next_node


class Solution:
    def insertAtFront(self, head, x: int):
        return Node(x, head)

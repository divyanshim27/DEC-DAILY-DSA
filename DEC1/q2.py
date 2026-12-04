# Count Nodes in a Linked List
class Node:
    def __init__(self, data: int, next_node=None):
        self.data = data
        self.next = next_node


class Solution:
    def getCount(self, head) -> int:
        count = 0
        curr = head
        while curr is not None:
            count += 1
            curr = curr.next
        return count

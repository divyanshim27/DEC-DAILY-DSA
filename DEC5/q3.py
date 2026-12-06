class Node:
    def __init__(self, data=0, next=None):
        self.data = data
        self.next = next


class Solution:
    def addOne(self, head):
        prev = None
        curr = head
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        rev_head = prev
        curr = rev_head
        carry = 1
        last = None

        while curr is not None and carry > 0:
            total = curr.data + carry
            curr.data = total % 10
            carry = total // 10
            last = curr
            curr = curr.next

        if carry > 0:
            last.next = Node(carry)

        prev = None
        curr = rev_head
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        return prev

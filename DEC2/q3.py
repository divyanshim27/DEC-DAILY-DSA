# Print Linked List in Reverse
class Solution:
    def printReverse(self, head) -> None:
        if head is None:
            return
        self.printReverse(head.next)
        print(head.val)

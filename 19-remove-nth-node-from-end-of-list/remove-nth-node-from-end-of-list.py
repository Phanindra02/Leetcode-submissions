# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy=ListNode(0,head)
        sl=fs=dummy
        while n:
            fs=fs.next
            n-=1
        if not fs:
            return head.next
        while fs.next:
            sl=sl.next
            fs=fs.next
        sl.next=sl.next.next

        return dummy.next
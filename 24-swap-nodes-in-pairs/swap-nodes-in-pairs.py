# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if (prev := head) and (curr := head.next):
            curr.next, prev.next = prev, self.swapPairs(curr.next)
            return curr
        return head

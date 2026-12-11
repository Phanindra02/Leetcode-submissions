# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        carry=0
        prev=res=ListNode()
        res.next=l1
        while l1 and l2:
            n=l1.val+l2.val+carry
            l1.val=n%10
            carry=n//10
            l1=l1.next
            l2=l2.next
            prev=prev.next
        
        while l1 or l2 or carry:
            if l1:
                n=l1.val+carry
                l1.val=n%10
                carry=n//10
                l1=l1.next
                prev=prev.next
            if l2:
                prev.next=l2
                prev=prev.next
                n=l2.val+carry
                l2.val=n%10
                carry=n//10
                l2=l2.next
            if not l1 and not l2 and carry:
                prev.next=ListNode(carry,None)
                carry=0
        return res.next
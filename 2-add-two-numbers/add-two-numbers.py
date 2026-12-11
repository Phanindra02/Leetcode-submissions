# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        carry = 0
        prev = res = ListNode()

        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            n = v1 + v2 + carry
            carry = n // 10
            digit = n % 10

            if l1:
                l1.val = digit
                prev.next = l1
                l1 = l1.next
                prev = prev.next
                if l2:
                    l2 = l2.next
            elif l2:
                l2.val = digit
                prev.next = l2
                l2 = l2.next
                prev = prev.next
            else:
                prev.next = ListNode(digit, None)
                prev = prev.next
                carry = 0

        return res.next
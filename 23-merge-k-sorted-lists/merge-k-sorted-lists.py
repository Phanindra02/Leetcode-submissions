# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lst: List[Optional[ListNode]]) -> Optional[ListNode]:
        h=r=ListNode(0)
        l=[]
        for i in lst:
            while i!=None:
                l.append(i.val)
                i=i.next
        l.sort()
        for i in l:
            r.next=ListNode(i)
            r=r.next
        return h.next
            
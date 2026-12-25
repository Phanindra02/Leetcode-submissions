# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, h: Optional[ListNode], k: int) -> Optional[ListNode]:
        a=r=ListNode(0)
        f=0
        while h:
            l=[]
            for _ in range(f,f+k):
                if h!=None:
                    l.append(h.val)
                    h=h.next
            if len(l)==k:
                l.reverse()
                for i in l:
                    r.next=ListNode(i)
                    r=r.next
            else:
                for i in l:
                    r.next=ListNode(i)
                    r=r.next
            f+=k
        return a.next
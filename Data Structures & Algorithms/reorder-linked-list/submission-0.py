# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None:
            return

        start = head
        l = head
        r = head.next

        if r is None:
            return

        while l.next is not None and r.next is not None:
            if r.next.next is None:
                new_l = l.next
                l.next = r.next
                # none becomes new_l
                r.next.next = new_l
                r.next = None

                l = new_l
                r = new_l
            
            r = r.next

        return
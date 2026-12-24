# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head is None:
            return
        
        l = head
        count = 1
        while l.next is not None:
            count+=1
            l = l.next
        
        l = head
        while l.next is not None and count - 1 > n:
            count -= 1
            l = l.next

        if count == n:
            head = l.next
            l.next = None
        else:
            node_to_remove = l.next
            l.next = node_to_remove.next    
            node_to_remove.next = None 
        
        return head
            


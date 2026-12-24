# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None or head.next is None:
            return False

        two_step_node = head.next

        while two_step_node is not None and head is not None:
            if two_step_node.val <= head.val:
                return True

            head = head.next # goes by one
            two_step_node = two_step_node.next
            
            if two_step_node is None:
                return False

            two_step_node = two_step_node.next


        return False
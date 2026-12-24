# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        next_node = head
        previous_node = None
        while next_node is not None:
            temp_node = next_node.next
            next_node.next = previous_node
            previous_node = next_node
            next_node = temp_node

        return previous_node


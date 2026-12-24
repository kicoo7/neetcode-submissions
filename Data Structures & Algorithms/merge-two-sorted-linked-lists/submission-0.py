# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        sorted_list = None
        sorted_list_pointer = None

        if list1 == None:
            return list2

        if list2 == None:
            return list1

        while (list1 is not None) and (list2 is not None):
                temp = None
                if list1.val <= list2.val:
                    temp = ListNode(list1.val, None)
                    list1 = list1.next
                else:
                    temp = ListNode(list2.val, None)
                    list2 = list2.next
                
                # first element
                if sorted_list == None:
                    sorted_list = temp
                    sorted_list_pointer = temp
                else:
                    sorted_list_pointer.next = temp
                    sorted_list_pointer = sorted_list_pointer.next
        
        while list1 != None:
            sorted_list_pointer.next = ListNode(list1.val, None)
            list1 = list1.next
            sorted_list_pointer = sorted_list_pointer.next
            
        while list2 != None:
            sorted_list_pointer.next = ListNode(list2.val, None)
            list2 = list2.next
            sorted_list_pointer = sorted_list_pointer.next

        return sorted_list


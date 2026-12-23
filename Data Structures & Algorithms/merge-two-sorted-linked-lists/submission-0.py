# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        ll = ListNode(None)
        ll_head = ll

        curr1 = list1
        curr2 = list2

        while curr1 is not None and curr2 is not None:
            if curr1.val <= curr2.val:
                ll.next = curr1
                ll = ll.next
                curr1 = curr1.next
            else:
                ll.next = curr2
                ll = ll.next
                curr2 = curr2.next

        if curr1 is not None:
            ll.next = curr1

        if curr2 is not None:
            ll.next = curr2

        return ll_head.next
        

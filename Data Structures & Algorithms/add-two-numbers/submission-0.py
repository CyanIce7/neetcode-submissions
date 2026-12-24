# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        new_ll = ListNode(None)
        new_ll_head = new_ll

        curr1 = l1
        curr2 = l2
        carry = 0

        while curr1 is not None and curr2 is not None:
            if curr1.val + curr2.val + carry >= 10:
                new_ll.next = ListNode(val=(curr1.val + curr2.val + carry) % 10)
                carry = 1
            else:
                new_ll.next = ListNode(val=curr1.val + curr2.val + carry)
                carry = 0
            new_ll = new_ll.next
            curr1 = curr1.next
            curr2 = curr2.next

        while curr1 is not None:
            dummy = 0
            if curr1.val + dummy + carry >= 10:
                new_ll.next = ListNode(val=(curr1.val + dummy + carry) % 10)
                carry = 1
            else:
                new_ll.next = ListNode(val=curr1.val + dummy + carry)
                carry = 0
            new_ll = new_ll.next
            curr1 = curr1.next
        
        while curr2 is not None:
            dummy = 0
            if curr2.val + dummy + carry >= 10:
                new_ll.next = ListNode(val=(curr2.val + dummy + carry) % 10)
                carry = 1
            else:
                new_ll.next = ListNode(val=curr2.val + dummy + carry)
                carry = 0
            new_ll = new_ll.next
            curr2 = curr2.next

        if curr1 is None and curr2 is None and carry == 1:
            new_ll.next = ListNode(val=1)

        return new_ll_head.next
    


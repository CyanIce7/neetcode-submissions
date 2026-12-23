# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        # Now, slow is at the middle of the list
        first_half = head
        second_half = slow.next

        # Reverse second half of linked list
        prev = slow.next = None
        curr = second_half

        while curr is not None:
            temp = curr.next
            curr.next = prev
            prev, curr = curr, temp
        
        second_half = prev

        # Merge the two lists
        while second_half is not None:
            temp1, temp2 = first_half.next, second_half.next
            first_half.next = second_half
            second_half.next = temp1
            first_half, second_half = temp1, temp2

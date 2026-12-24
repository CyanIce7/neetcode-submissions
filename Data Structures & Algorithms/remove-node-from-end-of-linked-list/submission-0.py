# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        count = 0

        while curr is not None:
            curr = curr.next
            count += 1

        req_index = count - n

        if req_index == 0:
            return head.next

        prev = None
        curr = head
        count = 0
        while count != req_index:
            prev, curr = curr, curr.next
            count += 1

        prev.next = curr.next

        return head
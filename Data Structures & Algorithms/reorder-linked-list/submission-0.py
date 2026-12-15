# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # the list is split into two halves
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        l2 = slow.next
        slow.next = None
        l1 = head

        # second half is reversed 
        prev = None
        curr = l2
        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        l2 = prev

        while l1 and l2:
            first_next = l1.next
            second_next = l2.next

            l1.next = l2
            l2.next = first_next

            l1 = first_next
            l2 = second_next


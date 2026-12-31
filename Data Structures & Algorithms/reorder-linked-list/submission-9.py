# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        #edge case
        if not head:
            return

        #find middle n split
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        slow.next = None

        # reversed 2nd list
        prev = None
        curr = second

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        #merge
        list1, list2 = head, prev

        while list2:
            temp1, temp2 = list1.next, list2.next

            list1.next = list2
            list2.next = temp1

            list1 = temp1
            list2 = temp2
        
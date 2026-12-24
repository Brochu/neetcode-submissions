# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find halfway
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse 2nd half
        second = slow.next
        prev = slow.next = None
        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp

        # Merge halves
        cur = head
        while prev:
            tmp0 = cur.next
            tmp1 = prev.next
            print(tmp0.val, cur.val, prev.val)

            cur.next = prev
            prev.next = tmp0
            prev = tmp1
            cur = tmp0
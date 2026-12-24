# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        cur = head
        for i in range(n):
            cur = cur.next if cur else None

        print(cur, cur.val if cur else 'N/A')

        prev = None
        result = head
        while cur:
            prev = result
            result = result.next
            cur = cur.next
        
        print(prev, prev.val if prev else 'N/A')
        print(result, result.val)
        if prev:
            prev.next = result.next
            return head
        else:
            return result.next;
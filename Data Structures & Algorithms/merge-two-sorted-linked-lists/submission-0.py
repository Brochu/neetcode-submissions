# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        start = None
        cur = None

        while not list1 is None and not list2 is None:
            if cur is None:
                if list1.val < list2.val:
                    start, cur = list1, list1
                    list1 = list1.next
                else:
                    start, cur = list2, list2
                    list2 = list2.next
            else:
                if list1.val < list2.val:
                    cur.next = list1
                    cur = list1
                    list1 = list1.next
                else:
                    cur.next = list2
                    cur = list2
                    list2 = list2.next

        if cur is None:
            return list2 if list1 is None else list1

        if not list1 is None:
            cur.next = list1
        if not list2 is None:
            cur.next = list2

        return start
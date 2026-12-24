# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None

        while len(lists) > 1:
            merged = []
            for i in range(0, len(lists), 2):
                lista = lists[i]
                listb = lists[i+1] if len(lists) > i+1 else None

                merged.append(self.mergeLists(lista, listb))
            lists = merged

        return lists[0];

    def mergeLists(self, a: Optional[ListNode], b: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        current = dummy
        while a and b:
            if a.val < b.val:
                current.next = a
                a = a.next
            else:
                current.next = b
                b = b.next
            current = current.next

        if a:
            current.next = a
        else:
            current.next = b
        return dummy.next
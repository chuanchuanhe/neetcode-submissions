# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # brute force 
        vals = []
        cur = list1
        while cur:
            vals.append(cur.val)
            cur = cur.next 
        cur = list2
        while cur:
            vals.append(cur.val)
            cur = cur.next 
        vals.sort()

        dummy = ListNode()
        cur = dummy
        for v in vals:
            node = ListNode(v)
            cur.next = node
            cur = cur.next

        return dummy.next

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # brute force 
        vals = []
        cur = head
        while cur:
            vals.append(cur.val)
            cur = cur.next
        newHead = None
        for v in vals:
            node = ListNode(v)
            node.next = newHead
            newHead = node
        return newHead
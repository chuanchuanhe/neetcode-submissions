# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
       # brute force 2
        vals = []
        cur = head
        while cur:
            vals.append(cur.val)
            cur = cur.next
        vals.reverse()
        dummy = ListNode()
        cur = dummy 
        for v in vals:
            node = ListNode(v)
            cur.next = node
            cur = node
        return dummy.next
        
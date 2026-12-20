# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # brute force 
        if not lists:
            return None 
        if len(lists) == 1 and not lists[0]:
            return None
        nodes = []
        for li in lists:
            while li:
                nodes.append(li.val)
                li = li.next
        nodes.sort()
        dummy = ListNode(0)
        cur = dummy
        for node in nodes:
            a = ListNode(node)
            cur.next = a
            cur = cur.next 
        return dummy.next 



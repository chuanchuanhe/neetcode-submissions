# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # merge sort, divide and conquer, recursion
        if not lists:
            return None 
        if len(lists) == 1 and lists[0] is None:
            return None 
        if len(lists) == 1 and lists[0]:
            return lists[0]

        i = 0
        j = len(lists) - i - 1
        mid = (i + j) // 2

        first = self.mergeKLists(lists[i : mid + 1])
        second = self.mergeKLists(lists[mid + 1 : j + 1])

        node = self.merge(first, second)

        return node 

    def merge(self, first: List[Optional[ListNode]], second: List[Optional[ListNode]]): 
        dummy = ListNode(0)
        cur = dummy
        cur1 = first
        cur2 = second
        while cur1 and cur2: 
            if cur1.val <= cur2.val:
                cur.next = cur1
                cur = cur.next
                cur1 = cur1.next
            else: 
                cur.next = cur2
                cur = cur.next
                cur2 = cur2.next
        if not cur1:
            cur.next = cur2
        else:
            cur.next = cur1
        
        return dummy.next 
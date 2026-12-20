# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # divide and conquer, iterative 
        if not lists:
            return None
        if len(lists) == 1 and not lists[0]:
            return None 
        if len(lists) == 1 and lists[0]:
            return lists[0]

        while len(lists) > 1:
            mergedLists = []
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                if i + 1 < len(lists):
                    l2 = lists[i + 1]
                    mergedLists.append(self.merge(l1, l2))
                else:
                    l2 = None 
                    mergedLists.append(self.merge(l1, l2))
            lists = mergedLists
        
        return lists[0]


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

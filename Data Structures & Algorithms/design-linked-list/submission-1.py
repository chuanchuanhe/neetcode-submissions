class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next 
        
class MyLinkedList:

    def __init__(self):
        self.dummy = ListNode()
        self.size = 0

    def get(self, index: int) -> int:
        if index >= self.size or index < 0:
            return -1
        else:
            cur = self.dummy
            for i in range(0, index + 1):
                cur = cur.next
            return cur.val

    def addAtHead(self, val: int) -> None:
        node = ListNode(val)
        node.next = self.dummy.next
        self.dummy.next = node
        self.size += 1

    def addAtTail(self, val: int) -> None:
        node = ListNode(val)
        cur = self.dummy
        while cur.next:
            cur = cur.next
        cur.next = node
        self.size += 1 

    def addAtIndex(self, index: int, val: int) -> None:
        if (index < self.size and index >= 0):
            node = ListNode(val)
            cur = self.dummy
            for i in range(0, index):
                cur = cur.next
            node.next = cur.next
            cur.next = node
            self.size += 1
        elif index == self.size:
            self.addAtTail(val)
        else:
            pass
        
    def deleteAtIndex(self, index: int) -> None:
        if (index < self.size and index >= 0):
            cur = self.dummy
            for i in range(0, index):
                cur = cur.next
            cur.next = cur.next.next
            self.size -= 1
        else:
            pass 

# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
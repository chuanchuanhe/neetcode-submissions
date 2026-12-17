class ListNode:
    def __init__(self, val=0, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next 

class MyLinkedList:

    def __init__(self):
        # doubly linked list
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0 

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        else:
            cur = self.head
            for i in range(0, index + 1):
                cur = cur.next
            return cur.val

    def addAtHead(self, val: int) -> None:
        node = ListNode(val)
        cur = self.head 
        tmp = cur.next
        cur.next = node
        node.prev = cur
        node.next = tmp
        tmp.prev = node

        self.size += 1

    def addAtTail(self, val: int) -> None:
        node = ListNode(val)
        cur = self.tail 
        tmp = cur.prev
        node.next = cur
        cur.prev = node
        node.prev = tmp
        tmp.next = node

        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        node = ListNode(val)
        if index > self.size or index < 0:
            pass
        elif index == self.size:
            self.addAtTail(val)
        else:
            cur = self.head
            for i in range(0, index + 1):
                cur = cur.next
            cur.prev.next = node
            node.prev = cur.prev
            node.next = cur
            cur.prev = node 
            self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if (index < self.size and index >= 0):
            cur = self.head
            for i in range(0, index + 1):
                cur = cur.next
            cur.prev.next = cur.next
            cur.next.prev = cur.prev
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
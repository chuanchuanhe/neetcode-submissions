class MyStack:

    def __init__(self):
        # using two queues (one queue is optimal)
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        if len(self.q1) == 0:
            self.q1.append(x)
        else:
            self.q1.append(x)
            for i in range(0, len(self.q1) - 1):
                a = self.q1.popleft()
                self.q2.append(a)
            for i in range(0, len(self.q2)):
                a = self.q2.popleft()
                self.q1.append(a)

    def pop(self) -> int:
        return self.q1.popleft()

    def top(self) -> int:
        return self.q1[0]

    def empty(self) -> bool:
        return (len(self.q1) == 0)


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
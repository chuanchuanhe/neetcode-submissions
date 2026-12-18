class BrowserHistory:

    def __init__(self, homepage: str):
        # dynamic array 
        self.history = [homepage]
        self.cur = 0
        self.size = 1

    def visit(self, url: str) -> None:
        if self.cur == len(self.history) - 1:
            self.history.append(url)
            self.cur += 1
            self.size += 1
        else:
            self.cur += 1
            self.history[self.cur] = url
            self.size = len(self.history[0:self.cur+1])

    def back(self, steps: int) -> str:
        if steps >= self.cur:
            self.cur = 0
            return self.history[0]
        else:
            self.cur = self.cur - steps 
            return self.history[self.cur]

    def forward(self, steps: int) -> str:
        if self.cur + steps >= self.size:
            self.cur = self.size - 1
            return self.history[self.cur]
        else: 
            self.cur = self.cur + steps
            return self.history[self.cur]



# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)
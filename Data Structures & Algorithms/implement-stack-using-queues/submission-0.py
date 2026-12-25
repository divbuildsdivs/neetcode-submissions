class MyStack:

    def __init__(self):
        self.stack = deque()
        

        

    def push(self, x: int) -> None:
        self.stack.append(x)
        

    def pop(self) -> int:
        dumpstack = deque()
        while len(self.stack) > 1:
            dumpstack.append(self.stack.popleft())
        popElement = self.stack.popleft()
        while len(dumpstack)> 0:
            self.stack.append(dumpstack.popleft())
        return popElement

    def top(self) -> int:
        dumpstack = deque()
        while len(self.stack) > 1:
            dumpstack.append(self.stack.popleft())
        topElement = self.stack[0]
        dumpstack.append(self.stack.popleft())
        while len(dumpstack) > 0:
            self.stack.append(dumpstack.popleft())
        return topElement

    def empty(self) -> bool:
        return len(self.stack) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
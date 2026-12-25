class MyQueue:

    def __init__(self):
        self.queue = []
        self.dumpqueue = []
        

    def push(self, x: int) -> None:
        while len(self.dumpqueue) > 0:
            self.queue.append(self.dumpqueue.pop())
        self.queue.append(x)
        

    def pop(self) -> int:
        while len(self.queue) > 0:
            self.dumpqueue.append(self.queue.pop())
        return self.dumpqueue.pop()
        

    def peek(self) -> int:
        while len(self.queue) > 0:
            self.dumpqueue.append(self.queue.pop())
        return self.dumpqueue[-1]

    def empty(self) -> bool:
        return len(self.queue) == 0 and len(self.dumpqueue) == 0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
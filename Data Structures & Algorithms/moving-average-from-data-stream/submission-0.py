class MovingAverage:

    def __init__(self, size: int):
       self.arr = []
       self.size = size
       self.curr_index = -1
       self.curr_total = 0

    def next(self, val: int) -> float:
        N = len(self.arr)
        if N == self.size:
            self.curr_index = (self.curr_index + 1) % self.size
            self.curr_total -= self.arr[self.curr_index]
            self.arr[self.curr_index] = val
        else:
            self.arr.append(val)

        self.curr_total += val

        return self.curr_total /len(self.arr)
        
        
        


# Your MovingAverage object will be instantiated and called as such:
# obj = MovingAverage(size)
# param_1 = obj.next(val)

import math
class MinStack:
    stack = None
    int_min = None

    def __init__(self):
        self.stack = []
        self.int_min = math.inf
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val < self.int_min:
            self.int_min = val
        

    def pop(self) -> None:
        _ = self.stack.pop(-1)
        if _ == self.int_min:
            if self.stack:
                self.int_min = min(self.stack)
            else:
                self.int_min = math.inf

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.int_min
        

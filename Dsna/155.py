class MinStack:

    def __init__(self):
        #1 regular stack to track insertion order
        #1 non-increasing stack to track min
        self.stk = []
        self.min_stk = []

    def push(self, value: int) -> None:
        self.stk.append(value)
        #check if stack is empty (first insertion)
        if not self.min_stk:
            self.min_stk.append(value)
        else:
            self.min_stk.append(min(self.min_stk[-1],value))

    #pop from both stacks
    def pop(self) -> None:
        self.stk.pop()
        self.min_stk.pop()

    #return last inserted 
    def top(self) -> int:
        return self.stk[-1]

    #return last in non-increasing stack
    def getMin(self) -> int:
        return self.min_stk[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
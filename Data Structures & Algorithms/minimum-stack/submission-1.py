class MinStack:

    def __init__(self):
        self.stk = []
        self.minstk = [] # stores the minimums
        
    def push(self, val: int) -> None:
        self.stk.append(val)
        if not self.minstk: # monotonic stack!
            self.minstk.append(val)
        elif val <= self.minstk[-1]: # new min found 
            # if we just do a normal if, this runs twice!
            self.minstk.append(val)

    def pop(self) -> None:
        curr = self.stk.pop()
        if curr == self.minstk[-1]:
            self.minstk.pop()

    def top(self) -> int:
        return self.stk[-1]

    def getMin(self) -> int:
        return self.minstk[-1]
        
        

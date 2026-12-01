import heapq
class MinStack:

    def __init__(self):
        self.MinStack=[]
        self.mini=[]

    def push(self, val: int) -> None:
        if len(self.mini)==0:
            self.mini.append(val)
        else:
            self.mini.append(min(val, self.mini[-1]))
            #learn this line

        self.MinStack.append(val)

    def pop(self) -> None:
        n=self.MinStack[len(self.MinStack)-1]
        self.MinStack.pop()
        self.mini.pop()

    def top(self) -> int:
        return self.MinStack[len(self.MinStack)-1]
        

    def getMin(self) -> int:
        return self.mini[-1]
        

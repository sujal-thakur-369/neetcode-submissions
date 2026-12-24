class Stack: 
    def __init__(self,val:int): 
        self.data = val 
        self.mini = 0 
        self.pre = None

class MinStack:

    def __init__(self):
        self.head = None  

    def push(self, val: int) -> None:
        if self.head is None: 
            self.head = Stack(val) 
            self.head.mini = val 
        else:
            temp = Stack(val) 
            temp.mini = min(self.head.mini,val)
            temp.pre = self.head 
            self.head = temp  

    def pop(self) -> None:
        if self.head: 
            self.head = self.head.pre
        

    def top(self) -> int:
        if self.head: 
            return self.head.data
        

    def getMin(self) -> int:
        if self.head: 
            return self.head.mini
        

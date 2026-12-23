class MyQueue:

    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()
        self.hold = "q1"
        

    def push(self, x: int) -> None:
        if self.hold == "q1":
            self.q1.append(x) 
        else: 
            self.q2.append(x)  

    def pop(self) -> int:
        if self.hold == "q1": 
            self.hold = "q2" 
            for i in range(1,len(self.q1)): 
                self.q2.append(self.q1[i]) 
            ans = self.q1[0]
            self.q1 = deque()
            return ans
        else: 
            self.hold = "q1"
            for i in range(1,len(self.q2)): 
                self.q1.append(self.q2[i])
            ans = self.q2[0]
            self.q2 = deque()
            return ans
    
    def peek(self) -> int:
        if self.hold == "q1": 
            return self.q1[0] 
        else: 
            return self.q2[0] 

    def empty(self) -> bool:
        # return True
        print(self.hold,len(self.q1))
        if self.hold == "q1": 
            return len(self.q1) == 0
        else: 
            return len(self.q2) == 0



        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
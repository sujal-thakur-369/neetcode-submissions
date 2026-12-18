class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = [] 
        for op in operations:
            if op == '+': 
                total = stack[-1]+stack[-1] 
                stack.append(int(total)) 
            elif op == 'C': 
                stack.pop() 
            elif op == 'D': 
                stack.append(int(stack[-1]*2)) 
            else:
                stack.append(int(op)) 
        return sum((stack))
        
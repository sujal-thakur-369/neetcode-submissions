class Solution:
    def isValid(self, s: str) -> bool:
        stack = [] 
        for ch in s: 
            if ch in "([{": 
                stack.append(ch) 
            else:
                top = stack.pop()
                if  (top == '(' and ch != ")" or 
                    top == '[' and ch != ']' or 
                    top == '{' and ch != '}'):
                    return False 
        return False if stack else True
        
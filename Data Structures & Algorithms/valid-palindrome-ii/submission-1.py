class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0 
        right = len(s)-1  
        skip = True
        while left <= right: 
            if s[left] != s[right] and not skip: 
                break 
            if s[left] != s[right] and skip: 
                left+=1
                skip = False 
                continue
            left+=1 
            right-=1  
        if skip or left > right: 
            return True   
        left = 0 
        right = len(s)-1  
        skip = True
        while left <= right: 
            if s[left] != s[right] and not skip: 
                return False 
            if s[left] != s[right] and skip: 
                right-=1
                skip = False 
                continue
            left+=1 
            right-=1
        return True

        
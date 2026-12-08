class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0 
        right = len(s)-1  
        skip = True
        while left <= right: 
            if s[left] != s[right] and not skip: 
                return False 
            if s[left] != s[right] and skip: 
                if s[left+1] == s[right]: 
                    left+=1 
                elif s[left] == s[right-1]: 
                    right-=1  
                else: 
                    return False
                skip = False 
                continue
            left+=1 
            right-=1 
        return True

        
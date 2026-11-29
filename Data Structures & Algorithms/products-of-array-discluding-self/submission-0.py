class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [] 
        total = 1
        for i in range(len(nums)): 
            if i == len(nums)-1: 
                res.append(res[i-1]) 
                continue
            total*=nums[i] 
            res.append(total) 
        all_next = 1 
        for i in range(len(nums)-2,-1,-1): 
            all_next*=nums[i+1] 
            if i > 0: 
                res[i] = all_next*res[i-1] 
            else: 
                res[i] = all_next 
        return res
        
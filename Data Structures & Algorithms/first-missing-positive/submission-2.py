class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        for i in range(len(nums)): 
            if nums[i] < 0: 
                nums[i] = 0 
        
        for i in range(len(nums)): 
            index = abs(nums[i])-1
            if index >= 0 and index < len(nums):
                if nums[index] == 0: 
                    nums[index] = -(len(nums)+1) 
                elif nums[index] > 0: 
                    nums[index] = -nums[index] 
                
        curr = 1 
        for i in range(len(nums)): 
            if nums[curr-1] >= 0: 
                return curr 
            curr+=1 
        return curr




        
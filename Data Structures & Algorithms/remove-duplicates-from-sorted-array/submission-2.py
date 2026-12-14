class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) == 1: 
            return 1 
        left = 1 
        right = 1 
        while right < len(nums): 
            if nums[right] == nums[right-1]: 
                while right < len(nums) and nums[right] == nums[right-1]: 
                    right+=1 
                if right < len(nums):
                    nums[left] = nums[right] 
                left+=1
                continue
            else: 
                left+=1 
            right+=1 
        return left-1
        
                
        
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) == 1: 
            return 1 
        left = 0
        right = 0 
        while right < len(nums): 
            while right < len(nums) and nums[right] == nums[left]: 
                right+=1 
            left+=1 
            if right < len(nums):
                nums[left] = nums[right] 
        return left
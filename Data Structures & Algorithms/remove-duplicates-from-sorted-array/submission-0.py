class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        count = 0
        for i in range(1,len(nums)):
            if nums[i] == nums[i-1]: 
                right = i 
                while right+1 < len(nums) and nums[right] <= nums[right+1]: 
                    nums[right],nums[right+1] = nums[right+1],nums[right] 
                    right+=1 
                count+=1
        return len(nums)-count

                
        
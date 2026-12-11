class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        count = 0
        i = 0
        while i < len(nums)-1:
            if len(nums)-1 == i+count: 
                break
            if nums[i] == nums[i+1]: 
                right = i+1
                while right+1 < len(nums) and nums[right] <= nums[right+1]: 
                    nums[right],nums[right+1] = nums[right+1],nums[right] 
                    right+=1 
                count+=1
            else: 
                i+=1
            
        return len(nums)-count

                
        
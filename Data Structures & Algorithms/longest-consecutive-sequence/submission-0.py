class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set() 
        if len(nums) == 0: 
            return 0
        for i in range(len(nums)): 
            seen.add(nums[i]) 
        total = 0 
        for i in range(len(nums)): 
            count = 0 
            curr = nums[i] 
            while curr in seen: 
                count+=1 
                curr+=1  
            total = max(total,count) 
        return total

        
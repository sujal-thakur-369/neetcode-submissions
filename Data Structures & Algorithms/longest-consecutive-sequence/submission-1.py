class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set() 
        if len(nums) == 0: 
            return 0
        for i in range(len(nums)): 
            seen.add(nums[i]) 
        total = 0 
        for key in seen:
            count = 0 
            curr = key 
            if curr-1 not in seen:
                while curr in seen: 
                    count+=1 
                    curr+=1  
            total = max(total,count) 
        return total

        
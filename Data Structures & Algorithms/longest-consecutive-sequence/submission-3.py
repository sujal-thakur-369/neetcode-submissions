class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0: 
            return 0
        sorted_nums = sorted(nums) 
        total = 1
        count = 1
        for i in range(1,len(nums)): 
            if sorted_nums[i]-sorted_nums[i-1] == 1: 
                count+=1 
            elif sorted_nums[i]-sorted_nums[i-1] == 0: 
                continue 
            else: 
                total = max(count,total) 
                count=1
            
        return max(total,count)

            
            

        
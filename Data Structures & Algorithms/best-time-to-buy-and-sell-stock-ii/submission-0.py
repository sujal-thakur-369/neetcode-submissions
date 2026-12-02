class Solution:
    def maxProfit(self, nums: List[int]) -> int:
        total = 0 
        buy = 0
        for i in range(len(nums)-1):
            if nums[i] < nums[i+1]: 
                total += nums[i+1]-nums[i] 
        return total
                 

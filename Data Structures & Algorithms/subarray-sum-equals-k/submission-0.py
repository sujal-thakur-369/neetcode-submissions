class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curr = 0 
        total = 0
        left = 0 
        for right in range(len(nums)): 
            curr+=nums[right] 
            while curr > k: 
                curr-=nums[left] 
                left+=1 
            if curr == k: 
                total+=1 
        while left < len(nums): 
            curr-=nums[left] 
            left+=1 
            if curr == k: 
                total+=1 
        return total 

        
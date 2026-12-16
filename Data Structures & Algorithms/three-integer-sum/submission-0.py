class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)
        for i in range(len(nums)):
            left = i+1 
            right = len(nums)-1 
            while left < right: 
                curr = nums[i]+nums[left]+nums[right]
                if curr == 0: 
                    res.append([nums[i],nums[left],nums[right]]) 
                    break 
                elif curr > 0: 
                    right-=1 
                else: 
                    left+=1 
        return res


        
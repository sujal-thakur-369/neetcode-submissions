class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)):
            left = i+1 
            right = len(nums)-1 
            if i > 0 and nums[i] == nums[i-1]:
                continue
            while left < right: 
                curr = nums[i]+nums[left]+nums[right]
                if curr == 0: 
                    res.append([nums[i],nums[left],nums[right]])
                    right-=1
                    while left < right and nums[right] == nums[right+1]: 
                        right-=1
                elif curr > 0: 
                    right-=1 
                else: 
                    left+=1 
        return res


        
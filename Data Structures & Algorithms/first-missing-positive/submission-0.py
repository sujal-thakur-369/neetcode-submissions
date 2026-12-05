class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        seen = Counter(nums) 
        res = 1 
        while res in seen: 
            res+=1 
        return res 
        
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(k): 
            pre = None
            for j in range(len(nums)+1): 
                if pre is None:
                    pre = nums[j]
                    temp = nums[j]
                    continue
                if j < len(nums):
                    temp = nums[j]
                nums[j%len(nums)] = pre 
                pre = temp


        
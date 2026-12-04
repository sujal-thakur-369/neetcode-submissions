class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = {0:1} 
        total = 0 
        curr = 0 
        for num in nums: 
            curr+=num 
            if curr-k in prefix: 
                total+=prefix[curr-k] 
            prefix[curr] = prefix.get(curr,0)+1 
        return total

        
class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        seen = {} 
        for num in nums: 
            seen[num] = seen.get(num,0)+1
            if len(seen) < 3: 
                continue 
            updated_seen = {}
            for key,count in seen.items(): 
                count-=1 
                if count != 0: 
                    updated_seen[key] = count 
            seen = updated_seen 
        ans = []
        for num in seen: 
            if nums.count(num) > len(nums)//3: 
                ans.append(num) 
        return ans


        
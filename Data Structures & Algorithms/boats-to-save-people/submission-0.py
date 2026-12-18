class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        if len(people) == 1: 
            return 1
        people.sort() 
        l,r = 0,len(people)-1
        count = 0
        while l <= r: 
            weight = people[l]+people[r] 
            if weight > limit: 
                count+=1 
                r-=1 
            elif weight <= limit: 
                count+=1 
                r-=1 
                l+=1 
        return count
        
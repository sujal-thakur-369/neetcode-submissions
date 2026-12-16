from collections import Counter
from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        cnt = Counter(nums)
        res = []

        if cnt.get(0, 0) >= 3:
            res.append([0, 0, 0])

        neg = sorted(x for x in cnt if x < 0)
        pos = sorted(x for x in cnt if x > 0)

        for a in neg:              # smallest value
            for c in pos:          # largest value
                b = -a - c         # middle value
                if b < a:          # c only grows, so b only shrinks
                    break
                if b > c:
                    continue
                if b not in cnt:
                    continue
                if b == a and cnt[a] < 2:
                    continue
                if b == c and cnt[c] < 2:
                    continue
                res.append([a, b, c])
        return res
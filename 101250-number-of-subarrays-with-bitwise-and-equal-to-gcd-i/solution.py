
from collections import defaultdict
from math import gcd
class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        r = 0
        d = defaultdict(int)
        for x in nums:
            n = defaultdict(int)
            n[x, x] += 1
            for (a, g), c in d.items():
                n[(a & x, gcd(g,x))] += c
            d = n
            for (a,g), c in d.items():
                if a == g:
                    r += c
        return r
        
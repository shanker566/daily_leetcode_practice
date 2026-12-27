from collections import defaultdict
class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        pos_s = defaultdict(list)
        pos_t = defaultdict(list)
        for i, ch in enumerate(s):
            pos_s[ch].append(i)
        for i, ch in enumerate(t):
            pos_t[ch].append(i)
        ans = 0
        for ch in pos_s:
            for i,j in zip(pos_s[ch],pos_t[ch]):
                ans += abs(i-j)
        return ans
        
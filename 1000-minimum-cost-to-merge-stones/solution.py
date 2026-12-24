from itertools import accumulate
from typing import List


class Solution:

    def mergeStones(self, stones: List[int], k: int) -> int:
        n = len(stones)
        if (n - 1) % (k - 1) != 0:
            return -1

        prefix = list(accumulate(stones, initial=0))
        inf = 10**18
        dp = [[0] * n for _ in range(n)]

        for length in range(k, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                best = inf
                for mid in range(i, j, k - 1):
                    cost = dp[i][mid] + dp[mid + 1][j]
                    if cost < best:
                        best = cost
                if (j - i) % (k - 1) == 0:
                    best += prefix[j + 1] - prefix[i]
                dp[i][j] = best

        return dp[0][n - 1]   #test

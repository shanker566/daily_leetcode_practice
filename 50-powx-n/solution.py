class Solution:
    def myPow(self, x: float, n: int) -> float:
        is_neg = n < 0
        n = abs(n)

        res = 1.0
        while n > 0:
            if n % 2 == 1:
                res *= x
            x *= x
            n //= 2

        return 1.0 / res if is_neg else res

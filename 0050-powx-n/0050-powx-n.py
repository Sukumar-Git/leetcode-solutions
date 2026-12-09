class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0

        # Handle negative exponents cleanly (avoids overflow when n == -2**31 in fixed-width ints)
        exp = abs(n)
        result = 1.0
        base = x

        while exp > 0:
            if exp & 1:  # Current lowest bit is 1
                result *= base
            base *= base
            exp >>= 1

        return (1.0 / result) if n < 0 else result
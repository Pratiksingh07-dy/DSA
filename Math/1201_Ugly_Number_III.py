
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        from math import gcd

        def lcm(x, y):
            return (x // gcd(x, y)) * y

        lcm_ab = lcm(a, b)
        lcm_bc = lcm(b, c)
        lcm_ac = lcm(a, c)

        lcm_abc = lcm(lcm_ab, c)

        def count(x):
            return (
                x // a +
                x // b +
                x // c -
                x // lcm_ab -
                x // lcm_bc -
                x // lcm_ac +
                x // lcm_abc
            )

        left = 1
        right = 2 * 10**9

        while left < right:
            mid = (left + right) // 2

            if count(mid) >= n:
                right = mid
            else:
                left = mid + 1

        return left

import math


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        """Binary-search the smallest value whose inclusion-exclusion count of multiples is at least n."""

        def lcm(x: int, y: int) -> int:
            return x // math.gcd(x, y) * y

        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        def count(x: int) -> int:
            return x // a + x // b + x // c - x // ab - x // ac - x // bc + x // abc

        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    tests = [
        (3, 2, 3, 5, 4),
        (4, 2, 3, 4, 6),
        (5, 2, 11, 13, 10),
    ]
    failed = False
    for n, a, b, c, expected in tests:
        got = sol.nthUglyNumber(n, a, b, c)
        if got == expected:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

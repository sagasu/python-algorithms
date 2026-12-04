class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        """Smallest i where s[i] equals the character mirrored from the other end."""
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("abcacbd", 1),
        ("abc", 1),
        ("abcdab", -1),
    ]
    failed = False
    for s, expected in tests:
        got = sol.firstMatchingIndex(s)
        if got == expected:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        """At most one replacement: leftmost prefix and rightmost suffix must leave a gap in t."""
        n, m = len(s), len(t)
        if n > m:
            return False

        earliest = [-1] * n
        j = 0
        prefix = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            earliest[i] = j
            j += 1
            prefix += 1
        if prefix == n:
            return True

        latest = [0] * n
        j = m - 1
        suffix = n
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            latest[i] = j
            j -= 1
            suffix = i

        for k in range(prefix + 1):
            if k + 1 < suffix:
                continue
            left = earliest[k - 1] if k else -1
            right = latest[k + 1] if k + 1 < n else m
            if left + 1 < right:
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("cat", "chat", True),
        ("plane", "apple", False),
    ]
    failed = False
    for s, t, expected in tests:
        got = sol.canMakeSubsequence(s, t)
        if got == expected:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

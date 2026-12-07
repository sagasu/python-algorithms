class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        """Greedy: feed each unfed hamster from the right when that cell is empty."""
        buckets = 0
        last = -2
        for i, ch in enumerate(hamsters):
            if ch != "H":
                continue
            if last == i - 1:
                continue
            if i + 1 < len(hamsters) and hamsters[i + 1] == ".":
                last = i + 1
                buckets += 1
            elif i > 0 and hamsters[i - 1] == ".":
                last = i - 1
                buckets += 1
            else:
                return -1
        return buckets


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("H..H", 2),
        (".H.H.", 1),
        (".HHH.", -1),
    ]
    failed = False
    for hamsters, expected in tests:
        got = sol.minimumBuckets(hamsters)
        if got == expected:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

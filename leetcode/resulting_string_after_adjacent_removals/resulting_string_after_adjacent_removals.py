class Solution:
    def resultingString(self, s: str) -> str:
        """Cancel the leftmost alphabet-adjacent pair with a stack; a and z are adjacent."""
        stack = []
        for ch in s:
            if stack and abs(ord(stack[-1]) - ord(ch)) in (1, 25):
                stack.pop()
            else:
                stack.append(ch)
        return "".join(stack)


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("abc", "c"),
        ("adcb", ""),
        ("zadb", "db"),
    ]
    failed = False
    for s, expected in tests:
        got = sol.resultingString(s)
        if got == expected:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

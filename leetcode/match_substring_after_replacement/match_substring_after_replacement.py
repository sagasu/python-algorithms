from typing import List


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        """Shift-And over one-step replacements: a sub char matches itself or one mapped char."""
        m = len(sub)
        at = [0] * 128
        for j, ch in enumerate(sub):
            at[ord(ch)] |= 1 << j

        accept = at[:]
        for old, new in mappings:
            accept[ord(new)] |= at[ord(old)]

        state = 0
        done = 1 << (m - 1)
        for ch in s:
            state = ((state << 1) | 1) & accept[ord(ch)]
            if state & done:
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]], True),
        ("fooleetbar", "f00l", [["o", "0"]], False),
        ("Fool33tbaR", "leetd", [["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]], True),
    ]
    failed = False
    for s, sub, mappings, expected in tests:
        got = sol.matchReplacement(s, sub, mappings)
        if got == expected:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

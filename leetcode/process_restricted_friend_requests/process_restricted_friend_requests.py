from __future__ import annotations


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        """Union-Find: accept a request only if no restriction crosses the two components."""
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        ans: list[bool] = []
        for u, v in requests:
            pu, pv = find(u), find(v)
            if pu == pv:
                ans.append(True)
                continue
            ok = True
            for x, y in restrictions:
                px, py = find(x), find(y)
                if (px == pu and py == pv) or (px == pv and py == pu):
                    ok = False
                    break
            if ok:
                parent[pv] = pu
            ans.append(ok)
        return ans


if __name__ == "__main__":
    sol = Solution()
    tests = [
        (3, [[0, 1]], [[0, 2], [2, 1]], [True, False]),
        (3, [[0, 1]], [[1, 2], [0, 2]], [True, False]),
        (
            5,
            [[0, 1], [1, 2], [2, 3]],
            [[0, 4], [1, 2], [3, 1], [3, 4]],
            [True, False, True, False],
        ),
    ]
    failed = False
    for n, restrictions, requests, expected in tests:
        got = sol.friendRequests(n, restrictions, requests)
        if got == expected:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

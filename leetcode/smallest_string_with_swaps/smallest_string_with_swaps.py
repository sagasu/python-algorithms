from __future__ import annotations


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        """Union-find swappable indices; sort each component's letters onto its indices."""
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                parent[ra] = rb
            elif rank[ra] > rank[rb]:
                parent[rb] = ra
            else:
                parent[rb] = ra
                rank[ra] += 1

        for a, b in pairs:
            union(a, b)

        groups: dict[int, list[int]] = {}
        for i in range(n):
            groups.setdefault(find(i), []).append(i)

        chars = list(s)
        for indices in groups.values():
            for i, ch in zip(indices, sorted(chars[i] for i in indices)):
                chars[i] = ch
        return "".join(chars)


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("dcab", [[0, 3], [1, 2]], "bacd"),
        ("dcab", [[0, 3], [1, 2], [0, 2]], "abcd"),
        ("cba", [[0, 1], [1, 2]], "abc"),
    ]
    failed = False
    for s, pairs, expected in tests:
        got = sol.smallestStringWithSwaps(s, pairs)
        if got == expected:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

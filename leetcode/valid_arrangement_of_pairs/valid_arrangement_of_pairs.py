from __future__ import annotations

from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        """Eulerian path (Hierholzer) on the directed graph of pairs."""
        graph: dict[int, list[int]] = defaultdict(list)
        out_degree: dict[int, int] = defaultdict(int)
        in_degree: dict[int, int] = defaultdict(int)
        for start, end in pairs:
            graph[start].append(end)
            out_degree[start] += 1
            in_degree[end] += 1

        node = pairs[0][0]
        for candidate in out_degree:
            if out_degree[candidate] - in_degree[candidate] == 1:
                node = candidate
                break

        stack = [node]
        route: list[int] = []
        while stack:
            edges = graph[stack[-1]]
            if edges:
                stack.append(edges.pop())
            else:
                route.append(stack.pop())
        route.reverse()
        return [[route[i], route[i + 1]] for i in range(len(route) - 1)]


def _is_valid(pairs: list[list[int]], arrangement: list[list[int]]) -> bool:
    if sorted(map(tuple, arrangement)) != sorted(map(tuple, pairs)):
        return False
    return all(
        arrangement[i][1] == arrangement[i + 1][0]
        for i in range(len(arrangement) - 1)
    )


if __name__ == "__main__":
    sol = Solution()
    tests = [
        [[5, 1], [4, 5], [11, 9], [9, 4]],
        [[1, 3], [3, 2], [2, 1]],
        [[1, 2], [1, 3], [2, 1]],
    ]
    failed = False
    for pairs in tests:
        got = sol.validArrangement(pairs)
        if _is_valid(pairs, got):
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

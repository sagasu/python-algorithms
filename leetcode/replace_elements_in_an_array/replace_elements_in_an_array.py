from typing import List


class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        """Map each current value to its index and apply replacements in order."""
        index = {value: i for i, value in enumerate(nums)}
        for old, new in operations:
            i = index.pop(old)
            nums[i] = new
            index[new] = i
        return nums


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]], [3, 2, 7, 1]),
        ([1, 2], [[1, 3], [2, 1], [3, 2]], [2, 1]),
    ]
    failed = False
    for nums, operations, expected in tests:
        got = sol.arrayChange(nums, operations)
        if got == expected:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

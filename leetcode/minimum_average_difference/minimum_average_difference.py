from typing import List


class Solution:
    # Prefix sums: integer averages of the left and right parts, then the smallest index of the minimum gap.
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0
        best_index = 0
        best_diff = 10**18
        for i, value in enumerate(nums):
            left += value
            right_count = n - i - 1
            left_avg = left // (i + 1)
            right_avg = 0 if right_count == 0 else (total - left) // right_count
            diff = abs(left_avg - right_avg)
            if diff < best_diff:
                best_diff = diff
                best_index = i
        return best_index


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ([2, 5, 3, 9, 5, 3], 3),
        ([0], 0),
    ]
    failed = False
    for nums, expected in tests:
        got = sol.minimumAverageDifference(nums)
        if got == expected:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        """Buy cheapest buy-one-get-one copies, then spend the rest on the cheapest item."""
        max_factor = 0
        min_price = items[0][1]
        for factor, price in items:
            if factor > max_factor:
                max_factor = factor
            if price < min_price:
                min_price = price

        freq = [0] * (max_factor + 1)
        for factor, _price in items:
            freq[factor] += 1

        # multiples[f] = how many items have a factor divisible by f.
        multiples = [0] * (max_factor + 1)
        for factor in range(1, max_factor + 1):
            if freq[factor] == 0:
                continue
            count = 0
            for multiple in range(factor, max_factor + 1, factor):
                count += freq[multiple]
            multiples[factor] = count

        # A copy that also yields one free item costs `price` and returns 2.
        # Two copies of the cheapest item also return 2 and cost `2 * min_price`,
        # so any deal at or above that price is never better.
        limit = min_price * 2
        offers = []
        for factor, price in items:
            free = multiples[factor] - 1
            if free > 0 and price < limit:
                offers.append((price, free))
        offers.sort()

        total = 0
        for price, free in offers:
            take = min(free, budget // price)
            if take == 0:
                break
            total += take * 2
            budget -= take * price
            if take < free:
                break

        total += budget // min_price
        return total


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ([[1, 6], [2, 4], [3, 5]], 19, 5),
        ([[2, 8], [1, 10], [6, 6], [4, 12], [5, 20], [5, 17]], 35, 7),
    ]
    failed = False
    for items, budget, expected in tests:
        got = sol.maximumSaleItems(items, budget)
        if got == expected:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

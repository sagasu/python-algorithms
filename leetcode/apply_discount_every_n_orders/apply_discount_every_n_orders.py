from __future__ import annotations


class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price = dict(zip(products, prices))
        self.customers = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        """Every nth customer pays (100 - discount) percent of the subtotal."""
        self.customers += 1
        bill = 0.0
        for pid, qty in zip(product, amount):
            bill += qty * self.price[pid]
        if self.customers % self.n == 0:
            bill *= (100 - self.discount) / 100
        return bill


if __name__ == "__main__":
    cashier = Cashier(
        3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100]
    )
    tests = [
        ([1, 2], [1, 2], 500.0),
        ([3, 7], [10, 10], 4000.0),
        ([1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1], 800.0),
        ([4], [10], 4000.0),
        ([7, 3], [10, 10], 4000.0),
        ([7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7], 7350.0),
        ([2, 3, 5], [5, 3, 2], 2500.0),
    ]
    failed = False
    for product, amount, expected in tests:
        got = cashier.getBill(product, amount)
        if abs(got - expected) < 1e-5:
            print("OK")
        else:
            print("FAIL")
            failed = True
    if failed:
        raise SystemExit(1)

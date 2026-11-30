'''
2026/11/30 daily challenge

simulation approach
'''


class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = 1.0 - (discount * 0.01)
        self.id2price = {i: v for i, v in zip(products, prices)}
        self.customer_count = 1

    def getBill(self, product: list[int], amount: list[int]) -> float:
        subtotal = sum(self.id2price[i] * x for i, x in zip(product, amount)) * 1.0
        if self.customer_count == self.n:
            self.customer_count = 0
            subtotal = subtotal * self.discount
        self.customer_count += 1
        return subtotal


class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.dis = discount/100
        self.curCust = 1
        self.n = n
        self.m = {}
        for i in range(len(products)):
            self.m[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        total = 0
        for i in range(len(product)):
            pid = product[i]
            total += self.m[pid] * amount[i]
        if self.curCust % self.n == 0:
            total -= (self.dis * total)
        self.curCust += 1
        return total


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)

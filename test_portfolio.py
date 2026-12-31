"""Run with: python -m unittest"""

import unittest
from portfolio import Portfolio


class PortfolioTest(unittest.TestCase):
    def test_buy_and_average_cost(self):
        p = Portfolio(1000)
        p.buy(2, 100)
        p.buy(2, 200)
        self.assertEqual((p.cash, p.shares, p.average_cost()), (400, 4, 150))

    def test_sell_keeps_average_cost(self):
        p = Portfolio(1000)
        p.buy(4, 100)
        p.sell(1, 300)
        self.assertEqual((p.cash, p.shares, p.average_cost()), (900, 3, 100))

    def test_rejects_orders_it_cannot_cover(self):
        p = Portfolio(100)
        p.buy(2, 100)
        p.sell(1, 100)
        self.assertEqual((p.cash, p.shares, p.average_cost()), (100, 0, 0))


if __name__ == "__main__":
    unittest.main()

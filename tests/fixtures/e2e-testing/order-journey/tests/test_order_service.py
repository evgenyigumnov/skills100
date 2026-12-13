import unittest

from src.order_service import create_order


class OrderServiceTests(unittest.TestCase):
    def test_calculates_total(self):
        order = create_order({"sku": "sample-item", "quantity": 3})
        self.assertEqual(order["total"], 375)


if __name__ == "__main__":
    unittest.main()

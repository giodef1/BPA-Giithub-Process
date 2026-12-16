import unittest
from inventory import reserve_stock


class TestInventory(unittest.TestCase):

    def test_valid_reservation(self):
        self.assertEqual(reserve_stock(100, 30), 70)

    def test_insufficient_stock(self):
        with self.assertRaises(ValueError):
            reserve_stock(10, 20)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            reserve_stock(100, -5)


if __name__ == "__main__":
    unittest.main()

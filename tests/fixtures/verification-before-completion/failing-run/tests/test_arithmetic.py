import unittest

from app.arithmetic import add


class ArithmeticTests(unittest.TestCase):
    def test_adds_positive_numbers(self):
        self.assertEqual(add(2, 3), 6)

    def test_adds_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)

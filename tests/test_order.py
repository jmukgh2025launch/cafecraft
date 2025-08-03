import unittest
import sys
import os

# Adds the parent folder (project root) to the system path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.order import calculate_total  # Now it should work!

#Line break

import unittest
from src.order import calculate_total  # use correct import path

class TestOrder(unittest.TestCase):
    def test_total(self):
        cart = [
            {"item": "tea", "quantity": 2, "price": 2.0},
            {"item": "cake slice", "quantity": 1, "price": 3.5}
        ]
        self.assertEqual(calculate_total(cart), 7.5)

if __name__ == '__main__':
    unittest.main()

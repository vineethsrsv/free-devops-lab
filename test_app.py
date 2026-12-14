import unittest

from app import add, subtract

class TestApplication(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(10, 20), 30)

    def test_subtraction(self):
        self.assertEqual(subtract(20, 5), 15)

if __name__ == "__main__":
    unittest.main()

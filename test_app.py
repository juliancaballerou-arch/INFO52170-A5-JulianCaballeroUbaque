import unittest
from app import greet, farewell


class TestApp(unittest.TestCase):
    def test_greet(self):
        result = greet("Julian")
        self.assertIn("Julian", result)
        self.assertIn("INFO 52170", result)

    def test_farewell(self):
        result = farewell("Julian")
        self.assertIn("Julian", result)


if __name__ == "__main__":
    unittest.main()

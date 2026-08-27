import unittest

from greet import greet


class GreetTests(unittest.TestCase):
    def test_greet_returns_friendly_message(self):
        self.assertEqual(greet("world"), "Hello, world!")

    def test_greet_includes_given_name(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")


if __name__ == "__main__":
    unittest.main()
